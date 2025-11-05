#!/usr/bin/env python3
"""
Test script to demonstrate all features of the University Database System
Run this after setting up the database: python seed.py
"""

import subprocess
import sys
from my_select import *

def run_command(cmd):
    """Run a CLI command and display the result"""
    print(f"\n{'='*70}")
    print(f"$ {cmd}")
    print('='*70)
    result = subprocess.run(cmd, shell=True, capture_output=False, text=True)
    return result.returncode == 0

def test_cli_operations():
    """Test all CLI CRUD operations"""
    print("\n" + "="*70)
    print("TESTING CLI OPERATIONS")
    print("="*70)
    
    # List existing data
    run_command("python main.py -a list -m Group")
    run_command("python main.py -a list -m Teacher")
    
    # Create operations
    print("\n--- CREATE OPERATIONS ---")
    run_command("python main.py -a create -m Teacher -n 'Dr. Test Teacher'")
    run_command("python main.py -a create -m Group -n 'TEST-GROUP'")
    run_command("python main.py -a create -m Student -n 'Test Student' -e 'test@example.com' --group-id 1")
    
    # List after creation
    print("\n--- LIST AFTER CREATION ---")
    run_command("python main.py -a list -m Teacher")
    
    # Update operations
    print("\n--- UPDATE OPERATIONS ---")
    run_command("python main.py -a update -m Teacher --id 1 -n 'Updated Teacher Name'")
    run_command("python main.py -a list -m Teacher")
    
    # Clean up test data
    print("\n--- CLEANUP ---")
    run_command("python main.py -a remove -m Group --id 4")

def test_queries():
    """Test all database queries"""
    print("\n" + "="*70)
    print("TESTING DATABASE QUERIES")
    print("="*70)
    
    try:
        print("\n1. Top 5 students by average grade:")
        result = select_1()
        if result:
            for i, row in enumerate(result, 1):
                print(f"   {i}. {row.name}: {row.avg_grade:.2f}")
        else:
            print("   No results")
        
        print("\n2. Average grade across entire stream:")
        result = select_4()
        if result:
            print(f"   Average: {result:.2f}")
        else:
            print("   No results")
        
        print("\n3. Teachers and their subjects:")
        result = select_5(1)
        if result:
            for subject in result:
                print(f"   - {subject.name}")
        else:
            print("   No results")
        
        print("\n4. Students in group 1:")
        result = select_6(1)
        if result:
            for student in result[:5]:  # Show first 5
                print(f"   - {student.name} ({student.group_name})")
            if len(result) > 5:
                print(f"   ... and {len(result) - 5} more")
        else:
            print("   No results")
        
        print("\n✓ All query tests completed successfully!")
        
    except Exception as e:
        print(f"\n✗ Error running queries: {e}")
        print("Make sure you've run 'python seed.py' first")

def main():
    """Run all tests"""
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║        University Database Management System - Test Suite            ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    print("\nThis test script demonstrates all features of the system.")
    print("Make sure you have:")
    print("  1. Started PostgreSQL (docker-compose up -d or docker run ...)")
    print("  2. Installed dependencies (pip install -r requirements.txt)")
    print("  3. Seeded the database (python seed.py)")
    
    input("\nPress Enter to start tests...")
    
    # Run tests
    test_cli_operations()
    test_queries()
    
    print("\n" + "="*70)
    print("ALL TESTS COMPLETED!")
    print("="*70)
    print("\nFor more information:")
    print("  - README.md: Full documentation")
    print("  - SETUP.md: Setup instructions")
    print("  - IMPLEMENTATION.md: Technical details")
    print("  - python main.py -h: CLI help")

if __name__ == '__main__':
    main()
