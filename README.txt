# Google Drive and Microsoft SharePoint Connectors

## Overview

This project implements connectors for Google Drive and Microsoft SharePoint/Graph API.

The connectors are designed to:

- Authenticate securely using OAuth
- Traverse files and folders
- Extract file metadata
- Download supported files
- Convert supported documents into standardized raw text
- Handle nested folders and ZIP archives
- Provide logging, retries and exception handling
- Keep credentials and configuration outside source code

## Project Structure

```text
drive-sharepoint-connectors/
├── google_drive/
│   ├── __init__.py
│   ├── connector.py
│   └── extractor.py
├── sharepoint/
│   ├── __init__.py
│   └── connector.py
├── config/
│   └── config.yaml
├── tests/
├── config_loader.py
├── logger.py
├── requirements.txt
├── .gitignore
└── README.md