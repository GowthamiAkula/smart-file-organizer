# Smart File Organizer

## Overview

Smart File Organizer is a rule-based command-line application that automatically organizes files from a source directory into categorized destination folders.

The application scans a watch directory, creates an index of files, applies configurable rules from a JSON configuration file, and moves files to their appropriate destinations.

The project demonstrates:

* Configuration-driven design
* File system operations
* Rule-based processing
* Pattern matching
* Extension matching
* Dry-run functionality
* Idempotent execution
* Safe file organization

---

## Project Structure

```text
SmartFileOrganizer/
│
├── organized/
│
├── src/
│   └── main.py
│
├── watch/
│
├── organizer-config.json
├── README.md
└── .gitignore
```

---

## Requirements

* Python 3.8 or later

---

## Installation

Clone the repository:

```bash
git clone https://github.com/GowthamiAkula/smart-file-organizer.git
cd SmartFileOrganizer
```

No external libraries are required.

The application only uses Python standard libraries:

* os
* json
* fnmatch
* shutil
* argparse

---

## Configuration

Application behavior is controlled through:

```text
organizer-config.json
```

Example:

```json
{
  "watchDirectory": "./watch",
  "outputDirectory": "./organized",
  "rules": [
    {
      "type": "pattern",
      "value": "invoice-*",
      "destination": "invoices"
    },
    {
      "type": "extension",
      "value": ".pdf",
      "destination": "documents/pdfs"
    },
    {
      "type": "extension",
      "value": ".jpg",
      "destination": "images"
    },
    {
      "type": "extension",
      "value": ".log",
      "destination": "logs"
    }
  ]
}
```

### Supported Rule Types

#### Pattern Rule

```json
{
  "type": "pattern",
  "value": "invoice-*",
  "destination": "invoices"
}
```

#### Extension Rule

```json
{
  "type": "extension",
  "value": ".pdf",
  "destination": "documents/pdfs"
}
```

---

## Running the Application

Run the organizer:

```bash
python src/main.py
```

---

## Dry Run Mode

Simulate file movement without changing the file system:

```bash
python src/main.py --dry-run
```

Example output:

```text
DRY RUN: Would move './watch/test.log' to './organized/logs/test.log'
```

---

## Example Workflow

### Files Before Execution

```text
watch/
├── invoice-001.pdf
├── document.pdf
└── image.jpg
```

### Run

```bash
python src/main.py
```

### Files After Execution

```text
organized/
├── invoices/
│   └── invoice-001.pdf
│
├── documents/
│   └── pdfs/
│       └── document.pdf
│
└── images/
    └── image.jpg
```

---

## Features

* Configuration-driven rules
* File indexing
* Extension-based organization
* Pattern-based organization
* Rule order enforcement
* Automatic directory creation
* Dry-run mode
* Idempotent execution
* Temporary index cleanup

---

## Idempotency

The organizer is idempotent.

Running the application multiple times on the same directory produces the same final result without duplicate processing or errors.

---

## Error Handling

The application safely handles:

* Missing files
* Existing directories
* Empty watch directories
* Unmatched files

---

## Author

Smart File Organizer Project Submission
