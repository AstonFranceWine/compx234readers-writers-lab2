# COMPX234 Lab Assignment 2: Readers-Writers Problem

## Course Information
- Course: COMPX234
- Assessment: Lab Assignment 2 (5% of total grade)
- Task: Implement a monitor-style solution for the Readers-Writers problem in Python

## Description
This program simulates multiple reader and writer threads accessing a shared resource using a monitor.
- **Reader threads**: Can read concurrently when no writer is active.
- **Writer threads**: Have exclusive access to the shared resource (no readers or other writers allowed).

## How to Run
1. Ensure you have Python 3 installed.
2. Run the program with:
   ```bash
   python readers_writers.py