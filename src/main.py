import os
import json
import fnmatch
import shutil
import argparse


def load_config():
    with open("organizer-config.json", "r") as config_file:
        return json.load(config_file)


def create_index(watch_directory):
    files_index = []

    for file_name in os.listdir(watch_directory):

        if file_name == "index.json":
            continue

        file_path = os.path.join(watch_directory, file_name)

        if os.path.isfile(file_path):
            files_index.append({
                "name": file_name,
                "path": file_path
            })

    index_path = os.path.join(
        watch_directory,
        "index.json"
    )

    with open(index_path, "w") as index_file:
        json.dump(files_index, index_file, indent=4)

    return files_index


def find_matching_rule(file_name, rules):

    for rule in rules:

        if rule["type"] == "extension":
            if file_name.endswith(rule["value"]):
                return rule

        elif rule["type"] == "pattern":
            if fnmatch.fnmatch(
                file_name,
                rule["value"]
            ):
                return rule

    return None


def move_file(
    file_info,
    destination,
    output_directory,
    dry_run=False
):

    destination_folder = os.path.join(
        output_directory,
        destination
    )

    destination_path = os.path.join(
        destination_folder,
        file_info["name"]
    )

    if dry_run:

        print(
            f"DRY RUN: Would move "
            f"'{file_info['path']}' "
            f"to '{destination_path}'"
        )

        return

    os.makedirs(
        destination_folder,
        exist_ok=True
    )

    shutil.move(
        file_info["path"],
        destination_path
    )

    print(
        f"Moved: {file_info['name']} -> {destination}"
    )


def remove_index_file(watch_directory):

    index_path = os.path.join(
        watch_directory,
        "index.json"
    )

    if os.path.exists(index_path):
        os.remove(index_path)
        print("Removed temporary index.json")


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--dry-run",
        action="store_true"
    )

    args = parser.parse_args()

    config = load_config()

    files = create_index(
        config["watchDirectory"]
    )

    if len(files) == 0:

        print(
            "No files found to organize."
        )

        remove_index_file(
            config["watchDirectory"]
        )

        return

    for file in files:

        matching_rule = find_matching_rule(
            file["name"],
            config["rules"]
        )

        if matching_rule:

            move_file(
                file,
                matching_rule["destination"],
                config["outputDirectory"],
                args.dry_run
            )

        else:

            print(
                f"No matching rule for "
                f"{file['name']}"
            )

    remove_index_file(
        config["watchDirectory"]
    )


if __name__ == "__main__":
    main()