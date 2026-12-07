import flet as ft

from config import save_key


async def setup(page: ft.Page):
    page.title = "OpenGPT | Setup"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#f5ebe0"
    page.padding = 30
    page.fonts = {
        "Roboto": "roboto.ttf",
        "Emoji": "NotoColorEmoji.ttf",
        "monospace": "robotomono.ttf",
    }
    page.window.icon = "icon.png"

    default_text_style = ft.TextStyle(
        color="#000000",
        font_family="Roboto",
        font_family_fallback=["Emoji"],
    )

    custom_theme = ft.Theme(
        use_material3=True,
        font_family="Roboto",
        color_scheme=ft.ColorScheme(
            primary="#000000",
            on_primary="#f5ebe0",
            surface="#f5ebe0",
            on_surface="#000000",
            outline="#000000",
        ),
        text_theme=ft.TextTheme(
            body_medium=default_text_style,
            body_large=default_text_style,
            body_small=default_text_style,
            title_medium=default_text_style,
            title_large=default_text_style,
            label_large=default_text_style,
        ),
    )

    page.theme = custom_theme
    page.dark_theme = custom_theme

    content_container = ft.Container(
        expand=True, bgcolor="#f5ebe0", alignment=ft.Alignment.CENTER
    )

    def show_step(step_control: ft.Control):
        content_container.content = step_control
        page.update()

    def step_welcome():
        return ft.Column(
            [
                ft.Text("Welcome!", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Start the setup here."),
                ft.Button("Continue", on_click=lambda _: show_step(step_disclaimer())),
            ],
            spacing=15,
        )

    def step_disclaimer():
        return ft.Column(
            [
                ft.Text("Disclaimer", size=24, weight=ft.FontWeight.BOLD),
                ft.Text(
                    "This app uses Flutter with Flet. "
                    "We store your data and API keys locally, but we do not guarantee you any security with this. "
                    "The keys do not go through a server besides of the model provider (Google and Groq)."
                ),
                ft.Row(
                    [
                        ft.OutlinedButton(
                            "Back", on_click=lambda _: show_step(step_welcome())
                        ),
                        ft.Button(
                            "Continue", on_click=lambda _: show_step(step_api_keys())
                        ),
                    ],
                    spacing=10,
                ),
            ],
            spacing=15,
        )

    def step_api_keys():
        groq_input = ft.TextField(
            password=True,
            can_reveal_password=True,
            label="Groq API key",
        )
        google_input = ft.TextField(
            password=True,
            can_reveal_password=True,
            label="Google API key",
        )
        tavily_input = ft.TextField(
            password=True,
            can_reveal_password=True,
            label="Tavily API key",
        )
        name_input = ft.TextField(
            label="Your name",
        )
        lang_input = ft.TextField(
            label="Your language",
        )
        age_input = ft.TextField(
            label="Your age",
        )

        def handle_continue(_):
            set_keys(
                groq=groq_input.value,
                google=google_input.value,
                tavily=tavily_input.value,
                age=age_input.value,
                lang=lang_input.value,
                name=name_input.value,
            )

        return ft.Column(
            [
                ft.Text("Data", size=24, weight=ft.FontWeight.BOLD),
                ft.Text(
                    "Fill in the data asked. Everything is optional, but you should have atleast one LLM API key."
                ),
                groq_input,
                google_input,
                tavily_input,
                name_input,
                age_input,
                lang_input,
                ft.Row(
                    [
                        ft.OutlinedButton(
                            "Back", on_click=lambda _: show_step(step_disclaimer())
                        ),
                        ft.FilledButton("Continue", on_click=handle_continue),
                    ],
                    spacing=10,
                ),
            ],
            spacing=15,
        )

    def step_done():
        return ft.Column(
            [
                ft.Text("You're all set!"),
                ft.Button("Start", on_click=lambda _: start_main_app()),
            ],
            spacing=15,
        )

    def set_keys(groq, google, tavily, age, name, lang):
        save_key("GROQ_API_KEY", groq)
        save_key("GOOGLE_API_KEY", google)
        save_key("TAVILY_API_KEY", tavily)
        save_key("LANGUAGE_KEY", lang)
        save_key("AGE_KEY", age)
        save_key("NAME_KEY", name)
        save_key("SETUP_COMPLETE", "True")
        show_step(step_done())

    async def start_main_app():
        await page.window.close()

    content_container.content = step_welcome()
    page.add(content_container)
    page.window.visible = True
    page.update()


async def main():
    await ft.run_async(setup)
