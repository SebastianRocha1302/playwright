from playwright.sync_api import sync_playwright, TimeoutError

def run(playwright):
    # Abrir navegador normal (no headless) para ver todo
    context = playwright.chromium.launch_persistent_context(
        user_data_dir="steam-profile",  # tu sesión real de Steam
        headless=False
    )

    page = context.new_page()
    page.goto("https://store.steampowered.com")

    # Buscar el juego
    page.get_by_role("combobox", name="Buscar en la tienda").click()
    page.get_by_role("combobox", name="Buscar en la tienda").fill("devil")
    page.get_by_role("link", name="Devil May Cry HD Collection").click()

    # -----------------------------
    # Selector de año (si aparece)
    try:
        year_selector = page.locator("#ageYear")
        if year_selector.is_visible(timeout=3000):  # espera hasta 3s
            year_selector.select_option("2003")
            page.get_by_role("button", name="Ver página").click()
    except TimeoutError:
        # si no aparece, sigue normal
        pass

    # Agregar al carrito
    page.get_by_role("button", name="Agregar al carrito").click()
    page.get_by_role("button", name="Ver mi carrito").click()

    input("Presiona Enter para cerrar...")
    context.close()

with sync_playwright() as playwright:
    run(playwright)
