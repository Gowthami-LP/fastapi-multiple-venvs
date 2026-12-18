# FastAPI Multiple Virtual Environments

## Objective

Run five independent FastAPI applications using five
separate Python virtual environments and different ports.

## Technologies

- Python
- FastAPI
- Uvicorn
- Virtual Environments

## Project Structure

- app1 - Port 8000
- app2 - Port 8001
- app3 - Port 8002
- app4 - Port 8003
- app5 - Port 8004

## Create Virtual Environments

```powershell
py -3.13 -m venv .venv1
py -3.13 -m venv .venv2
py -3.13 -m venv .venv3
py -3.13 -m venv .venv4
py -3.13 -m venv .venv5