from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from pathlib import Path

def scroll_and_snap(
    url,
    output_dir="scroll_screenshots",
    viewport_pause=0.7,
    overwrite=True,
    headless=True,
    delay_start=1.0,
):
    # Set Chrome options for headless optional
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument('--headless=new')
        options.add_argument('--window-size=1200,2400')
    driver = webdriver.Chrome(options=options)

    Path(output_dir).mkdir(parents=True, exist_ok=True)
    try:
        driver.get(url)
        time.sleep(delay_start)
        S = lambda: driver.execute_script('return window.scrollY')
        H = lambda: driver.execute_script('return document.body.scrollHeight')
        V = lambda: driver.execute_script('return window.innerHeight')
        total_height = H()
        viewport_height = V()
        n = 0

        scroll_points = list(range(0, total_height, viewport_height))
        # Ensure the last bit is captured if not perfectly divisible
        if not scroll_points or (scroll_points[-1] + viewport_height < total_height):
            scroll_points.append(total_height - viewport_height)
        seen_points = set()
        for scroll_y in scroll_points:
            if scroll_y in seen_points or scroll_y < 0:
                continue
            seen_points.add(scroll_y)
            driver.execute_script(f'window.scrollTo(0, {scroll_y});')
            time.sleep(viewport_pause)
            snap_name = f"{output_dir}/scroll_{n+1:02d}.png"
            if not overwrite:
                snapshot_path = Path(snap_name)
                if snapshot_path.exists():
                    # Find a new name
                    i = 2
                    while Path(f"{output_dir}/scroll_{n+1:02d}__{i}.png").exists():
                        i += 1
                    snap_name = f"{output_dir}/scroll_{n+1:02d}__{i}.png"
            driver.save_screenshot(snap_name)
            print(f"Saved screenshot: {snap_name}")
            n += 1
        print(f"Completed. {n} screenshots taken in '{output_dir}'.")

    finally:
        driver.quit()

# Example CLI usage:
if __name__ == "__main__":
    demo_url = "https://www.pypi.org/project/requests/"
    print("Scrolling demo page. Replace demo_url as needed.")
    scroll_and_snap(demo_url, output_dir="scroll_screenshots", headless=True)

