# Autonomous Pipe Inspection Rover
# Overview

This project presents an end-to-end autonomous robotic system for internal pipeline inspection. The system integrates embedded hardware, real-time sensing, and post-processing software to detect structural deformation and reconstruct pipe geometry in 3D.

The rover operates in confined, GPS-denied environments using LiDAR and ultrasonic sensing for navigation and obstacle avoidance. Collected data is stored and later processed in Python to generate interactive visualizations, geometric reconstructions, and deformation analysis.

# System Components
# Embedded Rover System

The rover is built around a Raspberry Pi and includes full mechanical and electrical integration. Hardware components include a motor-driven drivetrain, power distribution system, and onboard sensing.

Raspberry Pi for onboard processing
Motor drivers for differential drive control
14.8V battery system with buck converter and power distribution board
Rotary encoder for odometry-based position tracking (optional GPS support)
LD19 D500 LiDAR (360° DToF laser scanner) for spatial mapping
Ultrasonic sensor for obstacle detection and autonomous navigation

The rover operates autonomously using a rule-based control system:

If an obstacle is detected within a threshold distance using the ultrasonic sensor, the rover stops
The rover rotates until the forward path is clear
Navigation resumes once no obstacle is detected
Sensing and Data Collection

The system continuously collects LiDAR scan data to characterize pipe geometry. In addition:

Deformation detection is performed using LiDAR-derived geometric changes
When a deformation is detected, onboard video recording is triggered automatically
Data is logged with timestamps to enable synchronization between geometry, position, and video
Geometry and Analysis

Post-processing is used to reconstruct and analyze pipe structure:

Conversion of LiDAR data from polar to Cartesian coordinates
Filtering and processing of point cloud data
Cross-sectional reconstruction of pipe geometry along the rover path
Extraction of geometric features such as diameter and shape irregularities
Detection and analysis of structural deformation across pipe segments
Software and Visualization

A Python-based software interface is developed for post-processing and visualization of collected data.

# Technologies used:

Python
Open3D
Matplotlib
PyQt

# Key capabilities:

Interactive 3D visualization of LiDAR point clouds
Reconstruction of pipe geometry along the full inspection path
Visualization of rover position over time
Cross-sectional analysis at specific locations within the pipe
Access to time-synchronized data, including position, geometry, and deformation-triggered video footage
System Architecture

# The project is divided into two primary subsystems:

Embedded System (Rover)
Responsible for sensing, autonomy, and data acquisition
Software Interface (Python)
Responsible for data processing, visualization, and analysis
