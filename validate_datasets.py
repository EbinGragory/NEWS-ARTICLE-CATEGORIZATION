#!/usr/bin/env python3
import json
import os

def validate_dataset(file_path):
    """Validate that a dataset file is properly formatted"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if not isinstance(data, list):
            print(f"❌ {file_path}: Expected a list, got {type(data)}")
            return False
            
        for i, item in enumerate(data):
            if not isinstance(item, dict):
                print(f"❌ {file_path}: Item {i} is not a dictionary")
                return False
                
            if 'text' not in item:
                print(f"❌ {file_path}: Item {i} missing 'text' field")
                return False
                
            if 'category' not in item and 'predictedCategory' not in item:
                print(f"❌ {file_path}: Item {i} missing 'category' or 'predictedCategory' field")
                return False
                
            if not isinstance(item['text'], str) or len(item['text'].strip()) == 0:
                print(f"❌ {file_path}: Item {i} has invalid 'text' field")
                return False
                
        print(f"✅ {file_path}: Valid ({len(data)} items)")
        return True
        
    except json.JSONDecodeError as e:
        print(f"❌ {file_path}: Invalid JSON - {str(e)}")
        return False
    except Exception as e:
        print(f"❌ {file_path}: Error - {str(e)}")
        return False

def main():
    """Validate all dataset files"""
    print("Validating dataset files...\n")
    
    dataset_files = [
        'sample_dataset.json',
        'comprehensive_dataset.json',
        'alternative_dataset.json',
        'mixed_dataset.json'
    ]
    
    results = []
    for file_name in dataset_files:
        if os.path.exists(file_name):
            result = validate_dataset(file_name)
            results.append(result)
        else:
            print(f"⚠️  {file_name}: File not found")
            results.append(False)
    
    print(f"\nValidation complete: {sum(results)}/{len(results)} datasets valid")
    
    if not all(results):
        exit(1)

if __name__ == "__main__":
    main()