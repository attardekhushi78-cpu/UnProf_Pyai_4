<a id="top"></a>

# 🌤️ ScholarOps Weather Engine — Day 4 Submission

### A lightweight, exceptionally resilient Real-Time Weather Command Line Interface (CLI) utilizing external JSON REST API endpoints to fetch live environmental metrics.

<p align="center">
  A robust web-connected application mapping geographical coordinates and condition models without requiring complex local databases or private API authentication tokens.
  <br />
  <a href="https://drive.google.com/file/d/1QRAXtzLWlEIJjr8CwqUo8JCaU4jkgLEP/view?usp=sharing"><strong>Watch App Demo Video »</strong></a>
  <br />
  <br />
  <a href="https://github.com/attardekhushi78-cpu/unprof">Explore Codebase</a>
  ·
  <a href="https://github.com/attardekhushi78-cpu/unprof/issues">Report Bug</a>
  ·
  <a href="https://github.com/attardekhushi78-cpu/unprof/issues">Request Feature</a>
</p>

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#about-the-project">About The Project</a></li>
    <li><a href="#built-with">Built With</a></li>
    <li><a href="#getting-started">Getting Started</a></li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    
  </ol>
</details>

---

## About The Project

This project was built as the primary practical task submission for Day 4 of the Python Intermediate Internship framework. It covers external web streaming operations, network parsing latency, and robust fault-tolerance wrapping around online datasets.

### Key Highlights:
* **Multi-Tiered API Orchestration:** Automatically routes plain city strings into the Open-Meteo Geocoding system to extract latitude/longitude coordinates, then pipes those metrics straight into forecast microservices.
* **JSON Serialization Handling:** Parses raw text bytes received across standard web response blocks into highly indexable Python dictionary matrix arrays instantly.
* **Network Exception Shields:** Wraps standard web queries inside a broad `requests.exceptions.RequestException` catcher boundary to prevent application runtime terminal breaks if an internet drop occurs.

<p align="right">(<a href="#top">back to top</a>)</p>

### Built With

* [![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
* [![Requests](https://img.shields.io/badge/Requests_v2.31-HTTP_Library-blue?style=for-the-badge&logo=python&logoColor=white)](https://requests.readthedocs.io/)
* [![Open-Meteo](https://img.shields.io/badge/Open--Meteo-Free_Weather_API-orange?style=for-the-badge)](https://open-meteo.com/)

<p align="right">(<a href="#top">back to top</a>)</p>

---

## Getting Started

To initialize the internet connection communication paths and review the app execution thread locally, follow these simple environment steps.

### Prerequisites
* **Python 3.8 or higher** installed on your computer workspace environment.
* Install the industry-standard `requests` package mapping to your global runtime context:
  
  pip install requests


## Installation
Clone the assignment repository workspace down from GitHub:Bashgit clone [https://github.com/github_username/unprof.git](https://github.com/github_username/unprof.git)
Move your terminal focus directly into the target project folder:
cd unprof
Confirm your local Git remote tracking origin configurations:
git remote -v
UsageStepAction MatrixUnderlying Network / Data Stream ProcessingOutput Grid Interface1Boot App ModuleFires up the interactive console runner loop inside your terminal layer.python weather_app.py
2 : Provide Search CityInputs plain text city parameters (e.g. London, Tokyo, or Mumbai)..strip() input capture
3 : Coordinate MappingDispatches an outbound GET request packet to query geographical markers.Geocoding API Sync (HTTP 200)4Metric ParsingUnpacks dictionary streams to convert WMO numeric integer keys to strings.Temperature, Humidity Grid DisplayCode Implementation Showcase: The Geocoding Try-Except WrapperThe script protects runtime operations by wrapping remote server fetch actions inside specialized timeout parameters and error catch containers:Python# Dispatches clean GET communication threads to find coordinate parameters safely
try:
    response = requests.get(GEO_URL, timeout=10)
    
    # Verify standard network payload status checks
    if response.status_code == 200:
        data = response.json()
        if "results" in data and len(data["results"]) > 0:
            return data["results"][0]  # Extracts coordinates map
            
except requests.exceptions.RequestException:
    return None  # Safely intercepts connection leaks without throwing a crash trace
    
 ## Contributing
 
 Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any improvements you bring to optimizing this operational system workspace are highly valued.If you have a structural suggestion that would make this model better, please fork the repository workspace and open a clean pull request. You can also simply open an issue ticket flagged with the "enhancement" metadata tag.Execution Workflow:Fork the Project WorkspaceCreate your Feature Branch (git checkout -b feature/AmazingFeature)Commit your configuration updates safely (git commit -m 'Add some AmazingFeature')Push code updates directly to your tracking origin (git push origin feature/AmazingFeature)Open a professional Pull Request



