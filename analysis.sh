#!/bin/bash
#SBATCH --account=project_2018026
#SBATCH --partition=small
#SBATCH --time=00:05:00
#SBATCH --job-name=analysis_super_data
#SBATCH --ntasks=1

module load python-data
python analysis.py
