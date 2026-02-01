"""
Simple launcher for the Dijkstra GUI Application.
This script checks dependencies and launches the GUI app.
"""

import sys

def check_dependencies():
    """Check if all required dependencies are available."""
    missing_deps = []
    
    try:
        import tkinter
    except ImportError:
        missing_deps.append("tkinter")
    
    try:
        import networkx
    except ImportError:
        missing_deps.append("networkx")
    
    try:
        import matplotlib
    except ImportError:
        missing_deps.append("matplotlib")
    
    if missing_deps:
        print("❌ Missing dependencies:")
        for dep in missing_deps:
            print(f"   • {dep}")
        print("\nPlease install missing dependencies:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def main():
    """Main launcher function."""
    print("🚀 Dijkstra's Shortest Path Algorithm - GUI Application")
    print("=" * 55)
    
    # Check dependencies
    if not check_dependencies():
        input("Press Enter to exit...")
        sys.exit(1)
    
    print("✅ All dependencies found!")
    print("🎯 Launching GUI application...")
    
    try:
        # Import and run the GUI app
        from dijkstra_gui_app import main as run_gui
        run_gui()
    except Exception as e:
        print(f"❌ Error launching application: {e}")
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()