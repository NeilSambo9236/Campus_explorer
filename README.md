# Campus Explorer

## Pair Name: (AIRFLOW) by *IMPROGO AND SAMBO*

### A Python command-line application that gathers fictional user data from the JSONPlaceholder API and filters them by name and city, displaying matching users and exports the results in a JSON file in (outputs/ results.json.)

## Setup and Installation (make sure the file is in your C:Drive, strictly out of OneDrive)

1. Open cmd inside your C:Drive project folder (campus_explorer).
   
   replace the highlighted campus_explorer to (cmd) and press enter.

2. Inside the windows cmd, Create and activate the virtual environment:

   Commands:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate.bat
   ```

3. Install the required packages:
   ```bash
   python -m pip install -r requirements.txt
   ```

## How to Run the Program

```cmd
python main.py
```

## How to Run Tests

```bash
python -m pytest -v
```

## Example Input and Expected Output

### Example Input

```text
(.venv) C:\campus_explorer>python main.py
Enter name or keyword(press Enter to see all): Leanne
Enter city(press Enter to see all): Gwenborough
Save results to JSON? (y/n): y
```

### Expected Output:

```text
Found 1 matching record(s):
ID: 1 | Name: Leanne Graham | Email: Sincere@april.biz | City: Gwenborough | Company: Romaguera-Crona
Saved successfully to output/results.json
```
