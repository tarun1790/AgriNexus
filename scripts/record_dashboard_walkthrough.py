import os
import time
import cv2
import numpy as np
from playwright.sync_api import sync_playwright

def record_walkthrough():
    output_video_path = os.path.join(os.getcwd(), "AgriNexus_Working_Demo_Walkthrough.mp4")
    print("Starting automated video recording of AgriNexus dashboard...")

    # Video Writer Configuration (1920x1080 @ 15fps)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = 15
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

        print("1. Loading Dashboard at http://localhost:8000...")
        page.goto("http://localhost:8000", wait_until="networkidle")
        capture_seconds(3.0)

        # Step 1: Open Field Guide Modal
        print("2. Opening Field Guide & Masterclass Modal...")
        guide_btn = page.query_selector("#btn-guide-modal")
        if guide_btn:
            guide_btn.click()
            capture_seconds(3.5)
            # Scroll inside modal body
            page.evaluate("document.querySelector('.guide-modal-body').scrollTop = 300;")
            capture_seconds(2.5)
            close_guide = page.query_selector("#close-guide-btn")
            if close_guide:
                close_guide.click()
            capture_seconds(1.5)

        # Step 2: Tab 1 - Field Digital Twin & Action Pillars
        print("3. Inspecting Tab 1: Field Digital Twin & Decision Pillars...")
        page.evaluate("window.scrollTo(0, 0);")
        capture_seconds(3.0)
        page.evaluate("window.scrollTo(0, 450);")
        capture_seconds(3.0)

        # Step 3: Tab 2 - Remote Sensing & Radar Lab
        print("4. Inspecting Tab 2: Spaceborne Remote Sensing, SIF & SAR Radar...")
        tab2 = page.query_selector("button[data-tab='tab-remote-sensing']")
        if tab2:
            tab2.click()
            page.evaluate("window.scrollTo(0, 0);")
            capture_seconds(3.0)
            # Click on sub-grid cell
            cells = page.query_selector_all(".grid-cell")
            if len(cells) > 5:
                cells[5].click()
            capture_seconds(2.0)
            page.evaluate("window.scrollTo(0, 500);")
            capture_seconds(3.0)

        # Step 4: Tab 3 - Soil Health & 4-Zone VRA
        print("5. Inspecting Tab 3: Soil Health Card, VRA Precision & Hydrus-1D...")
        tab3 = page.query_selector("button[data-tab='tab-soil']")
        if tab3:
            tab3.click()
            page.evaluate("window.scrollTo(0, 0);")
            capture_seconds(3.0)
            page.evaluate("window.scrollTo(0, 500);")
            capture_seconds(3.0)

        # Step 5: Tab 4 - APMC Mandi Spatial Arbitrage
        print("6. Inspecting Tab 4: Mandi Spatial Arbitrage & ISOBUS Exporter...")
        tab4 = page.query_selector("button[data-tab='tab-analytics']")
        if tab4:
            tab4.click()
            page.evaluate("window.scrollTo(0, 0);")
            capture_seconds(3.0)
            page.evaluate("window.scrollTo(0, 450);")
            capture_seconds(3.0)

        # Step 6: Tab 5 - Sovereign Carbon MRV & Pest Biofix
        print("7. Inspecting Tab 5: Carbon MRV Token Minting & Pest Forecaster...")
        tab5 = page.query_selector("button[data-tab='tab-compliance']")
        if tab5:
            tab5.click()
            page.evaluate("window.scrollTo(0, 0);")
            capture_seconds(3.0)
            page.evaluate("window.scrollTo(0, 450);")
            capture_seconds(3.0)

        # Step 7: Tab 6 - Climate Simulator & Deep ANN Lab
        print("8. Inspecting Tab 6: Climate Simulator & PyTorch CUDA PINN-ANN Lab...")
        tab6 = page.query_selector("button[data-tab='tab-simulator']")
        if tab6:
            tab6.click()
            page.evaluate("window.scrollTo(0, 0);")
            capture_seconds(2.5)
            # Run climate sim
            run_sim = page.query_selector("#run-sim-btn")
            if run_sim:
                run_sim.click()
            capture_seconds(2.5)
            # Scroll to Deep ANN Lab
            page.evaluate("window.scrollTo(0, 700);")
            capture_seconds(2.0)
            # Click Train 5 Epochs
            train_ann = page.query_selector("#btn-train-epochs")
            if train_ann:
                train_ann.click()
            capture_seconds(3.5)

        # Step 8: Tab 7 - AI Foliar Pathology Diagnostics
        print("9. Inspecting Tab 7: Foliar Pathology Vision Scanner...")
        tab7 = page.query_selector("button[data-tab='tab-disease']")
        if tab7:
            tab7.click()
            page.evaluate("window.scrollTo(0, 0);")
            capture_seconds(2.5)
            # Click sample button
            samples = page.query_selector_all(".btn-sample")
            if len(samples) > 1:
                samples[1].click() # Chilli Anthracnose
            capture_seconds(2.5)
            if len(samples) > 2:
                samples[2].click() # Rice Blast
            capture_seconds(2.5)

        # Step 9: Tab 8 - Cross-Border Federated Learning
        print("10. Inspecting Tab 8: Federated Learning Network...")
        tab8 = page.query_selector("button[data-tab='tab-federated']")
        if tab8:
            tab8.click()
            page.evaluate("window.scrollTo(0, 0);")
            capture_seconds(2.5)
            fed_btn = page.query_selector("#btn-trigger-fed-round")
            if fed_btn:
                fed_btn.click()
            capture_seconds(3.0)

        # Step 10: Multi-Agent Copilot Drawer & Tree of Thoughts DAG
        print("11. Testing Multi-Agent Copilot Drawer & Tree of Thoughts...")
        copilot_btn = page.query_selector("#copilot-toggle-btn")
        if copilot_btn:
            copilot_btn.click()
            capture_seconds(2.5)
            # Click quick prompt chip
            chips = page.query_selector_all(".quick-chip")
            if chips:
                chips[0].click() # Mandi & MSP price prompt
            capture_seconds(4.5)
            if len(chips) > 1:
                chips[1].click() # 12-param Soil Health
            capture_seconds(4.5)

        capture_seconds(2.0)
        browser.close()

    out.release()
    print(f"\nVideo walkthrough successfully recorded and saved to: {output_video_path}")
    print(f"Total Frames Captured: {frames_captured} (~{frames_captured/fps:.1f} seconds)")

if __name__ == "__main__":
    record_walkthrough()
