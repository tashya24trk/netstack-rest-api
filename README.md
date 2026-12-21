# Netstack REST API – GraphHopper Route Finder

Python-based route finder application developed for the Cisco Networking Academy DEVASC Project.

## 1. Project Overview

Netstack REST API is a command-line application that integrates the GraphHopper REST API to search locations and calculate travel routes.

The application allows users to enter a starting location and destination, select a transportation profile, and view estimated travel duration, distance, and turn-by-turn directions.

## 2. Features

- Location search using GraphHopper Geocoding API.
- Route calculation using GraphHopper Routing API.
- Three transportation profiles:
  - Car
  - Bike
  - Foot
- Distance display in metric (kilometers) or imperial (miles).
- Estimated travel duration.
- Turn-by-turn navigation instructions.
- Input validation and API error handling.
- Secure API key configuration using environment variables.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development and CI environment |
| Requests | HTTP API communication |
| GraphHopper API | Geocoding and route calculation |
| Unittest | Automated unit testing |
| GitHub Actions | Continuous Integration |
| Git & GitHub | Version control and collaboration |

## 4. Requirements

- Python 3.12 or newer
- pip
- Internet connection
- GraphHopper API key

## 5. Installation

Clone the repository:

```bash
git clone https://github.com/tashya24trk/netstack-rest-api.git
cd netstack-rest-api
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 6. API Key Configuration

The application requires a GraphHopper API key.

Set the environment variable in Windows PowerShell:

```powershell
$env:GRAPHHOPPER_KEY="YOUR_API_KEY"
```

For Linux or macOS:

```bash
export GRAPHHOPPER_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your actual GraphHopper API key.

**Security:** Never commit your API key to the GitHub repository.

## 7. Running the Application

Run the application:

```bash
python app.py
```

The application will prompt for:

1. Transportation profile (car, bike, or foot).
2. Starting location.
3. Destination.
4. Distance unit (metric or imperial).

Example:

```text
Netstack Route Finder (type q to quit)

Profile, car/bike/foot [car]: car
Starting location: Pekanbaru
Destination: Dumai
Unit, metric/imperial [metric]: metric
```

The application displays the estimated duration, total distance, and navigation instructions.

Type `q` to exit the application.

## 8. Running Tests

Run the automated unit tests locally using Python unittest:

```bash
python -m unittest discover -s tests -t . -v
```

The project contains six test cases covering:

- Connection error handling.
- Output formatting.
- Location not found.
- Successful route calculation.
- Input validation.
- Invalid API key handling.

## 9. Continuous Integration (CI)

GitHub Actions is configured to automatically execute unit tests when code is pushed or a pull request is created.

Workflow configuration:

`.github/workflows/test.yml`

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs project dependencies.
4. Executes automated unit tests.
5. Reports the workflow result.

## 10. Project Repository

GitHub: https://github.com/tashya24trk/netstack-rest-api

Developed as part of the Cisco Networking Academy DEVASC Project.