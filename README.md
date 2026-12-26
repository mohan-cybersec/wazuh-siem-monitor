# Wazuh SIEM Monitoring System

## Project Overview

A Security Information and Event Management (SIEM) monitoring system built using Wazuh on Ubuntu Server 24.04.

The project monitors endpoint security events, detects suspicious activities, and displays security alerts through a custom web dashboard.

## Objectives

- Monitor endpoint security events.
- Detect suspicious login attempts.
- Collect and analyze security alerts.
- Monitor connected endpoints.
- Display security information through a web dashboard.
- Develop an Android application for mobile monitoring.

## Technologies Used

- Wazuh SIEM
- Ubuntu Server 24.04
- Docker
- Python
- FastAPI
- HTML, CSS and JavaScript
- Android Studio
- Kotlin

## System Architecture

1. Endpoint devices generate security events.
2. Wazuh agents collect endpoint events.
3. Wazuh Manager analyzes the events.
4. Security alerts are stored and processed.
5. The custom web dashboard displays monitoring information.
6. The Android application is planned to provide mobile access.

## Detection Demonstration

The project has successfully demonstrated Windows failed-login detection.

- Windows Event ID: 4625
- Wazuh Rule ID: 60122
- Alert Level: 5
- Event: Logon failure due to an unknown user or incorrect password.

## Project Status

- [x] Wazuh server setup
- [x] Wazuh dashboard setup
- [x] Windows endpoint connection
- [x] Custom web dashboard
- [x] Failed-login detection
- [ ] Android application completion
- [ ] Android notifications
- [ ] Automatic attack blocking

## Disclaimer

This project is developed for educational and defensive cybersecurity purposes.

Wazuh detection capabilities depend on configured rules, agents, and monitoring settings.

## Author

Cybersecurity Student
