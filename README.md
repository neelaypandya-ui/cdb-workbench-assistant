# CDB Workbench Assistant

A knowledge-based support tool for **Veeva CDB (Clinical Data Browser) Workbench** — available as both a CLI agent and a Flask web application.

Built to help clinical data managers, biostatisticians, and CDB users quickly find answers to common questions, troubleshoot errors, and navigate the CDB Workbench workflow.

---

## Features

- **39 Knowledge Base Topics** covering every area of CDB Workbench — navigation, listings, queries, checks, imports, exports, deployments, administration, and more
- **295 Inline Screenshots** pulled from official Veeva documentation with clickable lightbox zoom
- **22 Scenario-Based Guides** matching exact UI messages and error codes to step-by-step resolutions
- **CQL Reference** with syntax highlighting for Clinical Query Language
- **19 CDB Video Tutorial Links** organized by category (Filters, Review, Queries, Listing Builder)
- **Context-Aware "What Next" Guidance** — tell the assistant what you just did and get the next steps in the workflow
- **Full-Text Search** across all topics and scenarios with relevance scoring

## Architecture

```
cdb_workbench_agent.py    # CLI agent (standalone terminal interface)
cdb_web_app.py            # Flask web app (browser interface)
cdb_knowledge_data.py     # Knowledge base: topics, scenarios, next steps, follow-ups
templates/index.html      # Single-page web UI (HTML/CSS/JS)
```

## Quick Start

### Prerequisites

- Python 3.8+
- Flask (`pip install flask`)

### Run the Web UI

```bash
pip install flask
python cdb_web_app.py
```

Open **http://127.0.0.1:5050** in your browser.

### Run the CLI Agent

```bash
python cdb_workbench_agent.py
```

Type a topic number, paste an error message, or ask a question.

## Web UI Overview

- **Sidebar** — Browse all 39 topics organized into 7 categories
- **Search Bar** — Type questions, error codes, or paste exact CDB messages
- **Quick Actions** — One-click buttons for common tasks (Import 3PD, Create Check, Deploy, CQL Guide, Export Data, Error Codes)
- **Follow-Up Chips** — Clickable suggestions at the bottom of each response
- **Screenshot Lightbox** — Click any screenshot to enlarge it full-screen (Escape or click to close)
- **Responsive Layout** — Sidebar collapses on mobile

## Knowledge Base Coverage

| Category | Topics |
|----------|--------|
| Getting Started | Navigation, Search & Favorites |
| Listings | Overview, Using Listings, Sort & Filter, Actions, Custom Listings, Listing Builder |
| Data Quality | Queries, Checks, Views, Review Listings, Observations, Protocol Deviations |
| Data Management | EDC Import, 3PD Import, Reference Data, Package Config, Key Mapping, Audit Log, Errors |
| Export & Deployment | Exports, Export Audit Log, SFF API, Deployments, Cloning |
| Monitoring & Admin | Clean Patient Tracker, Review Dashboard, OpenEDC, Unblinding, Core Listings, Masking, Users, Notifications |
| Reference | CQL Reference, Administration, Troubleshooting, Video Tutorials |

## Example Queries

```
"this source has changes that requires an approval"
"how do I import 3rd party data"
"P-001"
"how do I create a check"
"my listing shows no data"
"I've imported packages, what next?"
"CQL examples"
```

## Image Proxy

Screenshots are sourced from the official Veeva CDMS Help site. The Flask app includes a built-in image proxy (`/api/img/`) that fetches images server-side with 24-hour caching, avoiding browser hotlink restrictions.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Web UI |
| POST | `/api/search` | Search topics and scenarios (`{"query": "..."}`) |
| GET | `/api/topic/<key>` | Fetch a specific topic by key |
| GET | `/api/img/<path>` | Image proxy for Veeva screenshots |

## License

This project is for internal use. Veeva, CDB Workbench, Vault EDC, and CDMS are trademarks of Veeva Systems Inc. Screenshots and documentation content are sourced from [Veeva CDMS Help](https://cdmshelp.veeva.com/).
