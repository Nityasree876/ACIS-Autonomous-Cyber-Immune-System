# ACIS – Autonomous Cyber Immune System

DevHack Phase 2 Prototype

## Overview
ACIS is a multi-agent AI-based cybersecurity system that autonomously detects, classifies, and responds to suspicious network traffic.

## Agents Implemented
1. Head Agent – Controls full workflow
2. Detection Agent – Detects abnormal traffic
3. Classification Agent – Identifies attack type
4. Response Agent – Blocks malicious IP and logs activity

## Execution Flow
Head Agent → Detection Agent → Classification Agent → Response Agent → Log Storage

## How to Run
1. Install Python
2. Navigate to project folder
3. Run:
   python main.py