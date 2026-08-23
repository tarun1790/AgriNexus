import os
import sys
import time
import subprocess
import urllib.request
import json
import cv2
import numpy as np
from playwright.sync_api import sync_playwright

def record_agrinexus_video():
    port = 8088
    output_video_path = os.path.join(os.getcwd(), "AgriNexus_Working_Demo_Walkthrough.mp4")
    print(f"1. Starting AgriNexus backend on port {port}...")

    # Start uvicorn server in background subprocess
    server_proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", str(port)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    # Wait for server to become healthy
    ready = False
    for _ in range(30):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/v1/health", timeout=1) as res:
                if res.status == 200:
                    data = json.loads(res.read().decode())
                    print("Backend is ready:", data.get("service"))
                    ready = True
                    break
        except Exception:
            time.sleep(0.5)

    if not ready:
        print("Failed to start AgriNexus backend server.")
        server_proc.kill()
        return

    print("2. Setting up 1080p Video Recording (1920x1080 @ 10fps)...")
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = 10
    width, height = 1920, 1080
    out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))
    frames_captured = 0

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(viewport={'width': width, 'height': height})
            page = context.new_page()

            def capture(duration_sec):
                nonlocal frames_captured
                num_frames = int(duration_sec * fps)
                for _ in range(num_frames):
                    screenshot_bytes = page.screenshot()
                    nparr = np.frombuffer(screenshot_bytes, np.uint8)
                    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                    if img.shape[0] != height or img.shape[1] != width:
                        img = cv2.resize(img, (width, height))
                    out.write(img)
                    frames_captured += 1
                    time.sleep(1.0 / fps)

            print(f"3. Loading AgriNexus Dashboard at http://127.0.0.1:{port}...")
            page.goto(f"http://127.0.0.1:{port}", wait_until="networkidle")
            capture(2.5)

            # Modal: Field Guide Masterclass
            print("4. Showing Field Guide & Masterclass Modal...")
            page.evaluate("document.getElementById('guide-modal-overlay')?.classList.remove('hidden');")
            capture(2.5)
            page.evaluate("document.querySelector('.guide-modal-body').scrollTop = 350;")
            capture(2.0)
            page.evaluate("document.getElementById('guide-modal-overlay')?.classList.add('hidden');")
            capture(1.0)

            # Tab 1: Field Digital Twin & Advisory
            print("5. Tab 1: Field Digital Twin & 4 Decision Pillars...")
            page.evaluate("document.getElementById('tab-btn-advisory')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.5)
            page.evaluate("window.scrollTo(0, 420);")
            capture(2.5)

            # Tab 2: Bharat AgData Hub & Mandis
            print("6. Tab 2: Bharat AgData Hub & Mandi Spatial Arbitrage...")
            page.evaluate("document.getElementById('tab-btn-bharat')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.5)
            page.evaluate("window.scrollTo(0, 450);")
            capture(2.5)

            # Tab 3: 3D Canopy & Terrain Twin
            print("7. Tab 3: 3D Canopy Twin...")
            page.evaluate("document.getElementById('tab-btn-3d')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.5)

            # Tab 4: Precision VRA Fertilizer Map
            print("8. Tab 4: Precision VRA Fertilizer Map & ISOBUS TaskData...")
            page.evaluate("document.getElementById('tab-btn-vra')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.5)
            page.evaluate("window.scrollTo(0, 480);")
            capture(2.5)

            # Tab 5: Soil Health & Carbon MRV Ledger
            print("9. Tab 5: 12-Parameter Soil Health Card & Carbon MRV...")
            page.evaluate("document.getElementById('tab-btn-soil')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.5)
            page.evaluate("window.scrollTo(0, 480);")
            capture(2.5)

            # Tab 6: Climate Simulator & Deep ANN Lab
            print("10. Tab 6: Climate Simulator & PyTorch CUDA PINN-ANN Lab...")
            page.evaluate("document.getElementById('tab-btn-simulator')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.0)
            page.evaluate("document.getElementById('run-sim-btn')?.click();")
            capture(2.0)
            page.evaluate("window.scrollTo(0, 680);")
            capture(1.5)
            page.evaluate("document.getElementById('btn-train-epochs')?.click();")
            capture(3.0)

            # Tab 7: AI Foliar Disease Scanner
            print("11. Tab 7: AI Foliar Disease Vision Scanner...")
            page.evaluate("document.getElementById('tab-btn-disease')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.0)
            page.evaluate("document.querySelectorAll('.btn-sample')[1]?.click();")
            capture(2.0)
            page.evaluate("document.querySelectorAll('.btn-sample')[2]?.click();")
            capture(2.0)

            # Tab 8: Federated DPI Network
            print("12. Tab 8: Federated Learning Network...")
            page.evaluate("document.getElementById('tab-btn-federated')?.click();")
            page.evaluate("window.scrollTo(0, 0);")
            capture(2.0)
            page.evaluate("document.getElementById('btn-trigger-fed-round')?.click();")
            capture(2.5)

            # Copilot Drawer & Tree-of-Thoughts DAG
            print("13. Multi-Agent Copilot Drawer & Tree of Thoughts DAG...")
            page.evaluate("document.getElementById('copilot-drawer')?.classList.remove('hidden');")
            capture(2.0)
            page.evaluate("document.querySelectorAll('.quick-chip')[0]?.click();")
            capture(4.0)
            page.evaluate("document.querySelectorAll('.quick-chip')[1]?.click();")
            capture(4.0)

            capture(1.5)
            browser.close()

    finally:
        out.release()
        server_proc.kill()

    print(f"\nSUCCESS! Demo video saved to: {output_video_path}")
    print(f"Total Frames Captured: {frames_captured} (~{frames_captured/fps:.1f}s)")

if __name__ == "__main__":
    record_agrinexus_video()
