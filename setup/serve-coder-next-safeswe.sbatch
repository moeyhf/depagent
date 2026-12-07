#!/bin/bash
#SBATCH --job-name=llm-coder-next-safeswe
#SBATCH --account=sxb1592_aisc
#SBATCH --partition=aisc
#SBATCH --qos=gpuext8
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gres=gpu:4
#SBATCH --cpus-per-task=64
#SBATCH --mem=128G
#SBATCH --time=24:00:00
#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user=mxy593@case.edu
#SBATCH --output=/home/mxy593/llm-serving/logs/%x-%j.out
#SBATCH --error=/home/mxy593/llm-serving/logs/%x-%j.err

set -eo pipefail
export CONFIG_FILE=/home/mxy593/llm-serving/config/qwen3-coder-next-safeswe.env
bash /home/mxy593/llm-serving/scripts/run.sh serve
