import json
from agent import run_conversation
from extractor import extract_lead_data
from storage import save_lead

def main():
    memory = run_conversation()

    print("\n--- Extracting lead data... ---\n")

    lead_data = extract_lead_data(memory)

    print("Extracted lead summary:")
    print(json.dumps(lead_data, indent=2))

    save_lead(lead_data)

if __name__ == "__main__":
    main()