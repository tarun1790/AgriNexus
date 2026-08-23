import os
import time
import cv2
import numpy as np
from playwright.sync_api import sync_playwright

def record_walkthrough():
    output_video_path = os.path.join(os.getcwd(), "AgriNexus_Working_Demo_Walkthrough.mp4")
    print("Starting automated video recording of AgriNexus dashboard...")

    # Video Writer Configuration (1920x1080 @ 10fps for smooth presentation pacing)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = 10
    width, height = 1920, 1080
    out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

    frames_captured = 0

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={'width': width, 'height': height})
        page = context.new_page()

        def capture_seconds(duration_sec):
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

        print("1. Loading AgriNexus Dashboard at http://127.0.0.1:8080...")
        page.goto("http://127.0.0.1:8080", wait_until="networkidle")
        capture_seconds(3.0)

        # Step 1: Open Field Guide Modal
        print("2. Opening Field Guide & Masterclass Modal...")
        page.evaluate("document.getElementById('guide-modal-overlay').classList.remove('hidden');")
        capture_seconds(3.0)
        page.evaluate("document.querySelector('.guide-modal-body').scrollTop = 350;")
        capture_seconds(2.0)
        page.evaluate("document.getElementById('guide-modal-overlay').classList.add('hidden');")
        capture_seconds(1.5)

        # Step 2: Tab 1 - Field Digital Twin & Action Pillars
        print("3. Inspecting Tab 1: Field Digital Twin & 4 Decision Pillars...")
        page.evaluate("document.getElementById('tab-btn-advisory')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(3.0)
        page.evaluate("window.scrollTo(0, 420);")
        capture_seconds(3.0)

        # Step 3: Tab 2 - Bharat AgData Hub & Mandis
        print("4. Inspecting Tab 2: Bharat AgData Hub & Mandi Spatial Arbitrage...")
        page.evaluate("document.getElementById('tab-btn-bharat')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(3.0)
        page.evaluate("window.scrollTo(0, 450);")
        capture_seconds(3.0)

        # Step 4: Tab 3 - 3D Canopy & Terrain Twin
        print("5. Inspecting Tab 3: 3D Canopy & Topographic Mesh Twin...")
        page.evaluate("document.getElementById('tab-btn-3d')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(3.0)
        page.evaluate("window.scrollTo(0, 450);")
        capture_seconds(2.5)

        # Step 5: Tab 4 - Precision VRA Fertilizer Map
        print("6. Inspecting Tab 4: Precision VRA Fertilizer Map & ISOBUS Exporter...")
        page.evaluate("document.getElementById('tab-btn-vra')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(3.0)
        page.evaluate("window.scrollTo(0, 500);")
        capture_seconds(3.0)

        # Step 6: Tab 5 - Soil & Carbon MRV Ledger
        print("7. Inspecting Tab 5: 12-Parameter Soil Health Card & Carbon MRV Ledger...")
        page.evaluate("document.getElementById('tab-btn-soil')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(3.0)
        page.evaluate("window.scrollTo(0, 500);")
        capture_seconds(3.0)

        # Step 7: Tab 6 - Climate Simulator & Deep ANN Lab
        print("8. Inspecting Tab 6: Climate Simulator & PyTorch CUDA PINN-ANN Lab...")
        page.evaluate("document.getElementById('tab-btn-simulator')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(2.5)
        page.evaluate("document.getElementById('run-sim-btn')?.click();")
        capture_seconds(2.5)
        page.evaluate("window.scrollTo(0, 680);")
        capture_seconds(2.0)
        page.evaluate("document.getElementById('btn-train-epochs')?.click();")
        capture_seconds(3.5)

        # Step 8: Tab 7 - AI Foliar Pathology Diagnostics
        print("9. Inspecting Tab 7: Foliar Pathology Vision Scanner...")
        page.evaluate("document.getElementById('tab-btn-disease')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(2.5)
        page.evaluate("document.querySelectorAll('.btn-sample')[1]?.click();") # Chilli Anthracnose
        capture_seconds(2.5)
        page.evaluate("document.querySelectorAll('.btn-sample')[2]?.click();") # Rice Blast
        capture_seconds(2.5)

        # Step 9: Tab 8 - Cross-Border Federated Learning
        print("10. Inspecting Tab 8: Federated Learning Network...")
        page.evaluate("document.getElementById('tab-btn-federated')?.click();")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(2.5)
        page.evaluate("document.getElementById('btn-trigger-fed-round')?.click();")
        capture_seconds(3.0)

        # Step 10: Multi-Agent Copilot Drawer & Tree of Thoughts DAG
        print("11. Testing Multi-Agent Copilot Drawer & Tree of Thoughts...")
        page.evaluate("document.getElementById('copilot-drawer').classList.remove('hidden');")
        capture_seconds(2.5)
        page.evaluate("document.querySelectorAll('.quick-chip')[0]?.click();") # Mandi & MSP prompt
        capture_seconds(4.5)
        page.evaluate("document.querySelectorAll('.quick-chip')[1]?.click();") # 12-param Soil Health
        capture_seconds(4.5)

        capture_seconds(2.0)
        browser.close()

    out.release()
    print(f"\nVideo walkthrough successfully recorded and saved to: {output_video_path}")
    print(f"Total Frames Captured: {frames_captured} (~{frames_captured/fps:.1f} seconds)")

if __name__ == "__main__":
    record_walkthrough()
