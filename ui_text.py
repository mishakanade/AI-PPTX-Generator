"""Every text of the interface in English and Russian.

The interface asks for a text by its key: tr("generate"). Texts with {placeholders} are
filled in by tr("slides_count", count=5). The language of the generated presentations does
not depend on this: it follows the language of the topic or the document.

To add a language: add a dictionary with the same keys to TEXTS and its name to LANGUAGES.
"""

LANGUAGES = {"en": "English", "ru": "Русский"}

TEXTS = {
    "en": {
        "page_caption": "Describe a topic, pick a design, and get an editable PowerPoint presentation.",
        "language": "Language",

        # AI provider
        "ai_header": "🤖 AI",
        "provider": "Who writes the content",
        "provider_gemini": "Gemini API",
        "provider_openai": "ChatGPT API (OpenAI)",
        "provider_claude": "Claude API (Anthropic)",
        "provider_chat": "Any AI chat (copy & paste)",
        "model": "Model",
        "model_help": "Leave empty for the default model.",
        "chat_mode_info": "💬 No API key needed: after you press Generate, the app gives you a request "
                          "to paste into ChatGPT, Claude, Gemini or any other AI chat.",

        # keys
        "keys_header": "🔑 API keys and model",
        "gemini_key": "Gemini API key",
        "openai_key": "OpenAI API key",
        "claude_key": "Anthropic API key",
        "unsplash_key": "Unsplash access key (optional)",
        "key_on_server": "Set on the server",
        "key_paste": "Paste your key",
        "key_no_photos": "Without it: no photos",
        "key_get": "Get one at {url}",
        "keys_note": "Keys typed here stay only in this browser session and are not saved.",
        "need_ai_key": (
            "🔑 **A {provider} API key is needed:** add it under **API keys and model** in the sidebar "
            "(get one at {url}). "
            "No key? Choose **Any AI chat (copy & paste)** as the AI."
        ),
        "no_unsplash_key": (
            "🖼️ No Unsplash key, so presentations will be generated without photos. "
            "Add one (https://unsplash.com/developers) under **API keys and model** in the sidebar or in `.env`."
        ),

        # content form
        "content": "Content",
        "more_settings": "⚙️ More settings",
        "more_settings_caption": "Audience, talk length, your data for charts, tone, amount of text, wishes.",
        "topic": "Presentation topic",
        "topic_placeholder": "The History of Space Exploration",
        "document": "Source document (optional)",
        "tone": "Tone",
        "text_amount": "Text amount per slide",
        "wishes": "Additional wishes (optional)",
        "wishes_placeholder": "Focus on the environmental impact",
        "num_slides": "Number of slides",
        "speaker_notes": "Write speaker notes",
        "speaker_notes_help": "What to say on each slide. Saved in the notes of the PowerPoint file.",
        "data_file": "Your data for charts (optional)",
        "data_file_help": "A CSV or Excel table: the first column holds labels, the others numbers. "
                          "Charts are drawn from these numbers exactly; the AI only chooses and explains them.",
        "data_error": "⚠️ {reason} The data was not used.",
        "data_loaded": "📊 Data: {tables} table(s), {charts} chart(s) prepared from your numbers.",
        "goal": "Purpose of the talk",
        "goal_help": "Sets the storyline: how the slides are ordered and what each one has to do.",
        "audience": "Audience (optional)",
        "audience_placeholder": "City council members / first-year students / investors",
        "minutes": "Length of the talk, minutes (optional)",
        "minutes_help": "Sets how much the speaker notes say. 0 = not set.",
        "auto_review": "Check and improve automatically",
        "auto_review_help": "After writing, the app checks every slide (topic-label titles, filler phrases, "
                            "repetitions, too much text…) and lets the AI fix what it found in a second pass.",
        "outline_first": "Show me the plan first",
        "outline_first_help": "The AI first proposes the list of slides; you edit it, then the slides are written.",
        "generate": "🚀 Generate presentation",
        "design_hint": "The design (style, colours, logo) can be changed at any time, even after generation.",

        # design
        "design": "Design",
        "undo": "↶ Undo: {change}",
        "undo_help": "Bring back the version before this change. The last 10 changes can be undone.",
        "change_edit": "text edits",
        "change_ai_fix": "the AI's fixes",
        "change_regen": "slide {number} rewritten",
        "change_photo": "photo on slide {number}",
        "tab_slides": "🖼️ Slides",
        "tab_design": "🎨 Design",
        "tab_quality": "🩺 Quality",
        "tab_edit": "✏️ Edit",
        "tab_photos": "📷 Photos",
        "tab_notes": "🎤 Notes",
        "design_preview": "How it looks now",
        "colour_theme": "Colour theme",
        "custom_colours": "✏️ Custom colours",
        "colour_bg": "Slide",
        "colour_title": "Titles",
        "colour_text": "Text",
        "colour_accent": "Accent",
        "adjusted": "Adjusted for readability: {names}.",
        "style": "Style",
        "transition": "Slide transition",
        "transition_help": "The animation PowerPoint plays when moving to the next slide.",
        "transition_none": "None",
        "transition_fade": "Fade",
        "transition_push": "Push",
        "transition_wipe": "Wipe",
        "logo": "Logo (optional)",
        "logo_help": "Placed in a free corner of every slide. A PNG with a transparent background looks best.",
        "logo_remove": "✖ Remove logo",
        "logo_not_image": "⚠️ The logo file is not a picture.",
        "selected": "✓ Selected",
        "select": "Select",

        # generation
        "doc_ignored": "⚠️ {reason} The document was ignored.",
        "doc_unsupported": "Unsupported file type: {name}.",
        "doc_damaged": "Could not read {name}: the file looks damaged.",
        "doc_empty": "No text found in {name}.",
        "doc_scan": "No text found in {name}. It may be a scan: pages stored as images, not text.",
        "doc_too_big": "{name} is too large to read: it unpacks to hundreds of megabytes.",
        "doc_long": "ℹ️ The document is long: only the first {used:,} of its {total:,} characters were used.",
        "status_digest": "Reading the long document: part {number} of {total}…",
        "doc_digested": "📚 The whole document was read in {parts} parts and the presentation was built from their digest.",
        "doc_digested_partly": "📚 The document was read in {parts} parts (of {total}); the rest was too long to include.",
        "add_key_first": "⚠️ Add a {provider} API key under **API keys and model** in the sidebar first.",
        "need_topic": "⚠️ Please enter a topic or upload a document!",
        "status_writing": "Writing the content with {provider}…",
        "status_photos": "Looking for photos on Unsplash…",
        "status_planning": "Planning the presentation with {provider}…",
        "status_done": "Content is ready",
        "status_failed": "Generation failed",
        "error": "❌ An error occurred: {error}",
        "error_details": "Technical details",
        "err_bad_key": "🔑 {provider} did not accept the API key. Check that it was copied completely, without "
                       "spaces, and that it is still active, or paste another one under **API keys and model** in the sidebar.",
        "err_quota": "💳 The {provider} account has no credit or quota left. Top up the balance or check the plan "
                     "in your {provider} account, or choose another AI in the sidebar.",
        "err_rate_limit": "⏳ {provider} reports too many requests right now, or this period's quota is used up. "
                          "Wait a minute and try again.",
        "err_model_not_found": "🧩 {provider} does not know the model “{model}”. Check the name in the **Model** "
                               "field, or leave it empty to use the default model.",
        "err_overloaded": "🌩️ {provider} is overloaded or temporarily unavailable. The app already retried; try again "
                          "in a few minutes or choose another AI.",
        "err_network": "🌐 No connection to {provider}. Check the internet connection, a VPN or a proxy, and try again.",
        "err_refused": "🚫 The AI declined to write this presentation. Try rephrasing the topic.",
        "err_unusable_answer": "🤔 The AI's answers could not be turned into slides, even after several attempts. "
                               "Try again, or choose another model.",
        "err_unknown": "❌ Something went wrong: {error}",
        "build_error": "❌ Could not build the presentation: {error}",
        "unsplash_limit": (
            "Unsplash rejected some requests: the key is invalid or its hourly limit is used up, "
            "so some slides have no photo."
        ),

        # result
        "result_caption": "{count} slides · {style} style · {theme}. "
                          "In the Design tab another style or theme redraws it with the same content.",
        "theme_named": "{name} theme",
        "theme_custom": "custom colours",
        "download": "📥 Download .pptx",
        "preview_note": "The preview is drawn by the browser and may differ slightly from PowerPoint "
                        "(for example if a font is not installed on this computer).",
        "notes_header": "🎤 Speaker notes",
        "title_slide": "Title slide",
        "notes_note": "The notes are also saved in the .pptx file: PowerPoint shows them in presenter view.",
        "credits_header": "📷 Photo credits",
        "credit_line": "- *{keyword}*: photo by [{author}]({url}) on [Unsplash]({unsplash})",
        "credits_note": "The same credits are saved in the speaker notes of the slides.",
        "json_header": "🔍 Generated content (JSON)",
        "example": "Example",
        "example_caption": "This is a built-in sample presentation drawn in the selected style and theme. "
                           "Fill in the form in the sidebar to generate your own (on a phone, open it "
                           "with the » button at the top left).",

        # editing
        "edit_header": "✏️ Edit slides",
        "edit_caption": "Change titles and text, or delete slides. The file is redrawn without a new "
                        "request to the AI; photos and speaker notes are kept.",
        "deck_title": "Presentation title",
        "deck_subtitle": "Subtitle",
        "slide_heading": "Slide {number} · {type}",
        "delete": "Delete",
        "slide_title": "Title",
        "slide_text": "Text",
        "author": "Author",
        "apply": "Apply changes",
        "keep_one": "⚠️ At least one slide must stay.",

        # copy & paste mode
        "chat_header": "💬 Ask any AI chat",
        "chat_steps": (
            "1. Copy the request below (the button appears in its top-right corner).\n"
            "2. Paste it into ChatGPT, Claude, Gemini or another AI chat and send it.\n"
            "3. Copy the whole answer, paste it below and press **Build presentation**. "
            "Photos are added automatically if an Unsplash key is set."
        ),
        "chat_answer": "The AI's answer",
        "chat_answer_placeholder": "Paste the whole answer here, including the JSON",
        "chat_file": "…or upload the answer as a file",
        "chat_build": "🧩 Build presentation",
        "chat_need_answer": "⚠️ Paste the AI's answer first.",
        "chat_bad_answer": (
            "❌ Could not read a presentation from this answer ({error}). Make sure you copied the "
            "whole answer including the JSON; if it was cut off, ask the chat to continue and paste it all."
        ),
        "regen_chat_show": "📋 Show the request",
        "regen_chat_apply": "Apply the answer",


        # quality check
        "status_reviewing": "Checking the slides and letting {provider} fix what was found…",
        "quality_header": "🩺 Quality check: {score}/100",
        "quality_clean": "No problems found: titles state takeaways, no filler, no repetitions, text fits.",
        "quality_caption": "Found by the app's own checks. Fix them by hand under Edit slides, or let the AI do it.",
        "fix_ai": "🪄 Fix with AI",
        "fix_working": "{provider} is editing the presentation…",
        "fix_not_better": "The AI's version was not better by these checks, so the current one is kept.",
        "fix_chat_show": "📋 Show the editing request",
        "fix_chat_apply": "Apply the edited version",
        "q_title_label": "Slide {n}: the title “{title}” only names a topic; a takeaway sentence works better.",
        "q_title_long": "Slide {n}: the title is long ({words} words).",
        "q_too_much_text": "Slide {n}: {words} words of bullets (the limit is {limit}).",
        "q_long_items": "Slide {n}: {count} texts are longer than {limit} words.",
        "q_filler": "Slide {n}: filler phrase “{phrase}”.",
        "q_stat_without_number": "Slide {n}: the figure “{value}” has no number in it.",
        "q_language_mix": "Slide {n}: written in a different language than the rest.",
        "q_repeat": "Slide {n}: repeats a point from slide {other}.",
        "q_same_type_run": "Slide {n}: the third “{type}” slide in a row.",
        "q_no_closing": "There is no closing slide with takeaways.",
        "q_missing_notes": "Speaker notes are missing on slides {slides}.",

        # outline
        "outline_header": "🗂️ The plan",
        "outline_caption": "Change the types and titles, delete slides or fill in an empty row to add one. "
                           "Then the AI writes the slides exactly by this plan.",
        "outline_type": "Type",
        "outline_title": "Title",
        "outline_focus": "What it says",
        "outline_delete": "Delete",
        "outline_new": "New slide",
        "outline_write": "✍️ Write the slides",
        "outline_empty": "⚠️ The plan needs at least one slide.",

        # projects
        "save_project": "💾 Save project",
        "save_project_help": "Everything in one file: text, photos, style and colours. Open it later to keep working.",
        "make_pdf": "📄 Make a PDF",
        "make_pdf_help": "Made by LibreOffice on this computer. Fonts may differ slightly from PowerPoint.",
        "download_pdf": "📥 Download PDF",
        "pdf_working": "LibreOffice is making the PDF…",
        "pdf_error": "❌ The PDF could not be made: {error}",
        "open_project": "📂 Open a saved project",
        "open_project_file": "Project file (.project.json)",
        "open_project_help": "A project saved here, or an AI chat's JSON answer saved as a file.",
        "project_error": "❌ Could not open this file: {error}",

        # photos
        "photos_caption": "Swap a slide's photo for another one from Unsplash, upload your own picture, or remove it.",
        "another_photo": "🔄 Another",
        "upload_photo": "Your own picture",
        "remove_photo": "✖ Remove",
        "no_photo": "No photo",
        "photo_not_image": "⚠️ This file is not a picture.",
        "photo_none_found": "⚠️ No other photo was found for “{keyword}”.",

        # regenerating one slide
        "regen_header": "🔄 Regenerate one slide",
        "regen_caption": "The AI rewrites only the chosen slide, keeping the rest. Optionally say what to change.",
        "regen_slide": "Slide",
        "regen_wish": "What to change (optional)",
        "regen_wish_placeholder": "Shorter, with an example / Turn it into a chart",
        "regen_button": "🔄 Regenerate",
        "regen_working": "{provider} is rewriting the slide…",
    },

    "ru": {
        "page_caption": "Опишите тему, выберите оформление и получите редактируемую презентацию PowerPoint.",
        "language": "Язык",

        "ai_header": "🤖 ИИ",
        "provider": "Кто пишет содержание",
        "provider_gemini": "Gemini API",
        "provider_openai": "ChatGPT API (OpenAI)",
        "provider_claude": "Claude API (Anthropic)",
        "provider_chat": "Любой ИИ-чат (копировать и вставить)",
        "model": "Модель",
        "model_help": "Оставьте пустым для модели по умолчанию.",
        "chat_mode_info": "💬 Ключ API не нужен: после нажатия «Создать» приложение выдаст запрос, "
                          "который нужно вставить в ChatGPT, Claude, Gemini или любой другой ИИ-чат.",

        "keys_header": "🔑 API-ключи и модель",
        "gemini_key": "Ключ Gemini API",
        "openai_key": "Ключ OpenAI API",
        "claude_key": "Ключ Anthropic API",
        "unsplash_key": "Ключ Unsplash (необязательно)",
        "key_on_server": "Задан на сервере",
        "key_paste": "Вставьте ключ",
        "key_no_photos": "Без него — без фото",
        "key_get": "Получить: {url}",
        "keys_note": "Введённые здесь ключи живут только в этой сессии браузера и нигде не сохраняются.",
        "need_ai_key": (
            "🔑 **Нужен ключ {provider} API:** добавьте его в **API-ключи и модель** на боковой панели "
            "(получить: {url}). "
            "Нет ключа? Выберите ИИ **Любой ИИ-чат (копировать и вставить)**."
        ),
        "no_unsplash_key": (
            "🖼️ Нет ключа Unsplash, поэтому презентации будут без фотографий. "
            "Добавьте его (https://unsplash.com/developers) в **API-ключи и модель** на боковой панели или в `.env`."
        ),

        "content": "Содержание",
        "more_settings": "⚙️ Ещё настройки",
        "more_settings_caption": "Аудитория, длительность, ваши данные для диаграмм, тон, объём текста, пожелания.",
        "topic": "Тема презентации",
        "topic_placeholder": "История освоения космоса",
        "document": "Документ-источник (необязательно)",
        "tone": "Тон",
        "text_amount": "Объём текста на слайде",
        "wishes": "Дополнительные пожелания (необязательно)",
        "wishes_placeholder": "Сделайте акцент на влиянии на экологию",
        "num_slides": "Количество слайдов",
        "speaker_notes": "Писать заметки докладчика",
        "speaker_notes_help": "Что говорить на каждом слайде. Сохраняется в заметках файла PowerPoint.",
        "data_file": "Ваши данные для диаграмм (необязательно)",
        "data_file_help": "Таблица CSV или Excel: в первом столбце подписи, в остальных числа. "
                          "Диаграммы строятся точно по этим числам; ИИ только выбирает их и объясняет.",
        "data_error": "⚠️ {reason} Данные не использованы.",
        "data_loaded": "📊 Данные: таблиц — {tables}, подготовлено диаграмм — {charts}.",
        "goal": "Цель выступления",
        "goal_help": "Задаёт схему повествования: в каком порядке идут слайды и что каждый должен сделать.",
        "audience": "Аудитория (необязательно)",
        "audience_placeholder": "Депутаты гордумы / первокурсники / инвесторы",
        "minutes": "Длительность выступления, минут (необязательно)",
        "minutes_help": "Определяет объём заметок докладчика. 0 — не задано.",
        "auto_review": "Проверить и улучшить автоматически",
        "auto_review_help": "После написания приложение проверяет каждый слайд (заголовки-ярлыки, «вода», "
                            "повторы, слишком много текста…) и даёт ИИ исправить найденное вторым проходом.",
        "outline_first": "Сначала показать план",
        "outline_first_help": "ИИ сначала предложит список слайдов; вы его поправите, и только потом пишутся слайды.",
        "generate": "🚀 Создать презентацию",
        "design_hint": "Оформление (стиль, цвета, логотип) можно менять когда угодно, даже после генерации.",

        "design": "Оформление",
        "undo": "↶ Отменить: {change}",
        "undo_help": "Вернуть версию до этого изменения. Можно отменить 10 последних изменений.",
        "change_edit": "правка текста",
        "change_ai_fix": "исправления ИИ",
        "change_regen": "слайд {number} пересоздан",
        "change_photo": "фото на слайде {number}",
        "tab_slides": "🖼️ Слайды",
        "tab_design": "🎨 Оформление",
        "tab_quality": "🩺 Качество",
        "tab_edit": "✏️ Правка",
        "tab_photos": "📷 Фото",
        "tab_notes": "🎤 Заметки",
        "design_preview": "Как это выглядит сейчас",
        "colour_theme": "Цветовая палитра",
        "custom_colours": "✏️ Свои цвета",
        "colour_bg": "Фон",
        "colour_title": "Заголовки",
        "colour_text": "Текст",
        "colour_accent": "Акцент",
        "adjusted": "Подправлено для читаемости: {names}.",
        "style": "Стиль",
        "transition": "Переход между слайдами",
        "transition_help": "Анимация, которую PowerPoint показывает при смене слайда.",
        "transition_none": "Без перехода",
        "transition_fade": "Растворение",
        "transition_push": "Сдвиг",
        "transition_wipe": "Появление",
        "logo": "Логотип (необязательно)",
        "logo_help": "Ставится в свободный угол каждого слайда. Лучше всего — PNG с прозрачным фоном.",
        "logo_remove": "✖ Убрать логотип",
        "logo_not_image": "⚠️ Файл логотипа не похож на картинку.",
        "selected": "✓ Выбран",
        "select": "Выбрать",

        "doc_ignored": "⚠️ {reason} Документ не использован.",
        "doc_unsupported": "Неподдерживаемый тип файла: {name}.",
        "doc_damaged": "Не удалось прочитать {name}: файл, похоже, повреждён.",
        "doc_empty": "В файле {name} нет текста.",
        "doc_scan": "В файле {name} нет текста. Возможно, это скан: страницы сохранены картинками.",
        "doc_too_big": "Файл {name} слишком велик: в распакованном виде это сотни мегабайт.",
        "doc_long": "ℹ️ Документ длинный: использованы первые {used:,} из {total:,} символов.",
        "status_digest": "Читаю длинный документ: часть {number} из {total}…",
        "doc_digested": "📚 Документ прочитан целиком, по частям ({parts}); презентация построена по их конспекту.",
        "doc_digested_partly": "📚 Документ прочитан по частям: {parts} из {total}; остальное не вошло из-за объёма.",
        "add_key_first": "⚠️ Сначала добавьте ключ {provider} API в **API-ключи и модель** на боковой панели.",
        "need_topic": "⚠️ Введите тему или загрузите документ!",
        "status_writing": "{provider} пишет содержание…",
        "status_photos": "Ищу фотографии на Unsplash…",
        "status_planning": "{provider} составляет план…",
        "status_done": "Содержание готово",
        "status_failed": "Генерация не удалась",
        "error": "❌ Произошла ошибка: {error}",
        "error_details": "Технические подробности",
        "err_bad_key": "🔑 {provider} не принял API-ключ. Проверьте, что он скопирован целиком, без пробелов, и всё ещё "
                       "действует, или вставьте другой в **API-ключи и модель** на боковой панели.",
        "err_quota": "💳 На аккаунте {provider} закончились деньги или квота. Пополните баланс или проверьте тариф "
                     "в личном кабинете {provider}, либо выберите другой ИИ на боковой панели.",
        "err_rate_limit": "⏳ {provider} сообщает о слишком большом числе запросов или об исчерпанной квоте на этот "
                          "период. Подождите минуту и попробуйте снова.",
        "err_model_not_found": "🧩 {provider} не знает модель «{model}». Проверьте название в поле **Модель** или "
                               "оставьте его пустым, чтобы взять модель по умолчанию.",
        "err_overloaded": "🌩️ {provider} перегружен или временно недоступен. Приложение уже повторило попытки; "
                          "попробуйте через несколько минут или выберите другой ИИ.",
        "err_network": "🌐 Нет связи с {provider}. Проверьте интернет, VPN или прокси и попробуйте снова.",
        "err_refused": "🚫 ИИ отказался писать эту презентацию. Попробуйте сформулировать тему иначе.",
        "err_unusable_answer": "🤔 Ответы ИИ не удалось превратить в слайды даже после нескольких попыток. "
                               "Попробуйте ещё раз или выберите другую модель.",
        "err_unknown": "❌ Что-то пошло не так: {error}",
        "build_error": "❌ Не удалось собрать презентацию: {error}",
        "unsplash_limit": (
            "Unsplash отклонил часть запросов: ключ неверный или исчерпан часовой лимит, "
            "поэтому на некоторых слайдах нет фото."
        ),

        "result_caption": "Слайдов: {count} · стиль {style} · {theme}. "
                          "Во вкладке «Оформление» можно сменить стиль и палитру: текст останется тем же.",
        "theme_named": "палитра {name}",
        "theme_custom": "свои цвета",
        "download": "📥 Скачать .pptx",
        "preview_note": "Превью рисует браузер, поэтому оно может немного отличаться от PowerPoint "
                        "(например, если на компьютере нет нужного шрифта).",
        "notes_header": "🎤 Заметки докладчика",
        "title_slide": "Титульный слайд",
        "notes_note": "Заметки сохранены и в файле .pptx: PowerPoint показывает их в режиме докладчика.",
        "credits_header": "📷 Авторы фотографий",
        "credit_line": "- *{keyword}*: фото [{author}]({url}), [Unsplash]({unsplash})",
        "credits_note": "Те же подписи сохранены в заметках к слайдам.",
        "json_header": "🔍 Сгенерированное содержание (JSON)",
        "example": "Пример",
        "example_caption": "Это встроенная демонстрационная презентация в выбранном стиле и палитре. "
                           "Заполните форму на боковой панели, чтобы создать свою (на телефоне она "
                           "открывается кнопкой » вверху слева).",

        "edit_header": "✏️ Правка слайдов",
        "edit_caption": "Меняйте заголовки и текст или удаляйте слайды. Файл перерисуется без нового "
                        "запроса к ИИ; фото и заметки сохранятся.",
        "deck_title": "Название презентации",
        "deck_subtitle": "Подзаголовок",
        "slide_heading": "Слайд {number} · {type}",
        "delete": "Удалить",
        "slide_title": "Заголовок",
        "slide_text": "Текст",
        "author": "Автор",
        "apply": "Применить",
        "keep_one": "⚠️ Должен остаться хотя бы один слайд.",

        "chat_header": "💬 Спросите любой ИИ-чат",
        "chat_steps": (
            "1. Скопируйте запрос ниже (кнопка появляется в его правом верхнем углу).\n"
            "2. Вставьте его в ChatGPT, Claude, Gemini или другой ИИ-чат и отправьте.\n"
            "3. Скопируйте весь ответ, вставьте его ниже и нажмите **Собрать презентацию**. "
            "Фото добавятся сами, если задан ключ Unsplash."
        ),
        "chat_answer": "Ответ ИИ",
        "chat_answer_placeholder": "Вставьте сюда весь ответ вместе с JSON",
        "chat_file": "…или загрузите ответ файлом",
        "chat_build": "🧩 Собрать презентацию",
        "chat_need_answer": "⚠️ Сначала вставьте ответ ИИ.",
        "chat_bad_answer": (
            "❌ Не удалось прочитать презентацию из этого ответа ({error}). Проверьте, что скопирован "
            "весь ответ вместе с JSON; если он оборвался, попросите чат продолжить и вставьте всё целиком."
        ),
        "regen_chat_show": "📋 Показать запрос",
        "regen_chat_apply": "Применить ответ",

        "status_reviewing": "Проверяю слайды, {provider} исправляет найденное…",
        "quality_header": "🩺 Проверка качества: {score}/100",
        "quality_clean": "Проблем не найдено: заголовки — тезисы, без «воды» и повторов, текст помещается.",
        "quality_caption": "Найдено собственными проверками приложения. Исправьте вручную в «Правке слайдов» или поручите ИИ.",
        "fix_ai": "🪄 Исправить с ИИ",
        "fix_working": "{provider} редактирует презентацию…",
        "fix_not_better": "Версия ИИ по этим проверкам не оказалась лучше, поэтому оставлена текущая.",
        "fix_chat_show": "📋 Показать запрос на правку",
        "fix_chat_apply": "Применить исправленную версию",
        "q_title_label": "Слайд {n}: заголовок «{title}» только называет тему; лучше сформулировать вывод.",
        "q_title_long": "Слайд {n}: длинный заголовок ({words} слов).",
        "q_too_much_text": "Слайд {n}: {words} слов в пунктах (предел — {limit}).",
        "q_long_items": "Слайд {n}: {count} текста(ов) длиннее {limit} слов.",
        "q_filler": "Слайд {n}: «вода» — «{phrase}».",
        "q_stat_without_number": "Слайд {n}: в цифре «{value}» нет числа.",
        "q_language_mix": "Слайд {n}: написан на другом языке, чем остальные.",
        "q_repeat": "Слайд {n}: повторяет мысль со слайда {other}.",
        "q_same_type_run": "Слайд {n}: третий подряд слайд типа «{type}».",
        "q_no_closing": "Нет итогового слайда с выводами.",
        "q_missing_notes": "Нет заметок докладчика на слайдах {slides}.",

        "outline_header": "🗂️ План",
        "outline_caption": "Поменяйте типы и заголовки, удалите слайды или заполните пустую строку, чтобы добавить. "
                           "Затем ИИ напишет слайды строго по этому плану.",
        "outline_type": "Тип",
        "outline_title": "Заголовок",
        "outline_focus": "О чём слайд",
        "outline_delete": "Удалить",
        "outline_new": "Новый слайд",
        "outline_write": "✍️ Написать слайды",
        "outline_empty": "⚠️ В плане должен быть хотя бы один слайд.",

        "save_project": "💾 Сохранить проект",
        "save_project_help": "Всё в одном файле: текст, фото, стиль и цвета. Откройте его позже, чтобы продолжить.",
        "make_pdf": "📄 Сделать PDF",
        "make_pdf_help": "Делается программой LibreOffice на этом компьютере. Шрифты могут немного отличаться от PowerPoint.",
        "download_pdf": "📥 Скачать PDF",
        "pdf_working": "LibreOffice делает PDF…",
        "pdf_error": "❌ Не удалось сделать PDF: {error}",
        "open_project": "📂 Открыть сохранённый проект",
        "open_project_file": "Файл проекта (.project.json)",
        "open_project_help": "Проект, сохранённый здесь, или JSON-ответ ИИ-чата, сохранённый в файл.",
        "project_error": "❌ Не удалось открыть файл: {error}",

        "photos_caption": "Замените фото на слайде другим с Unsplash, загрузите свою картинку или уберите фото.",
        "another_photo": "🔄 Другое",
        "upload_photo": "Своя картинка",
        "remove_photo": "✖ Убрать",
        "no_photo": "Без фото",
        "photo_not_image": "⚠️ Этот файл не похож на картинку.",
        "photo_none_found": "⚠️ Другого фото для «{keyword}» не нашлось.",

        "regen_header": "🔄 Пересоздать один слайд",
        "regen_caption": "ИИ перепишет только выбранный слайд, остальные останутся как есть. "
                         "Можно написать, что изменить.",
        "regen_slide": "Слайд",
        "regen_wish": "Что изменить (необязательно)",
        "regen_wish_placeholder": "Короче и с примером / Сделай диаграммой",
        "regen_button": "🔄 Пересоздать",
        "regen_working": "{provider} переписывает слайд…",
    },
}

GOALS = {
    "en": {"inform": "Inform / overview", "persuade": "Persuade / proposal", "teach": "Teach / lecture",
           "report": "Report / results", "pitch": "Pitch / investors"},
    "ru": {"inform": "Рассказать / обзор", "persuade": "Убедить / предложение", "teach": "Обучить / лекция",
           "report": "Отчитаться / результаты", "pitch": "Питч / инвесторы"},
}

# Names of the choices in the form. The internal values (the keys) never change.
TONES = {
    "ru": {"💼 Professional": "💼 Деловой", "🚀 Creative / Pitch Deck": "🚀 Креативный / питч",
           "📚 Educational / Academic": "📚 Учебный / научный"},
}
TEXT_AMOUNTS = {
    "ru": {"Paragraph-style": "Абзацы", "Talking-Points-Style": "Тезисы для выступления",
           "Balanced": "Сбалансированно"},
}
STYLE_DESCRIPTIONS = {
    "ru": {
        "minimal": "Воздух, тонкие линии, спокойный шрифт",
        "editorial": "Заголовки с засечками, фото до края",
        "corporate": "Полоса заголовка, плотные цветные блоки",
        "soft": "Скруглённые карточки, мягкие тени",
        "bold": "Градиенты, крупные заголовки",
    },
}

SLIDE_TYPES = {
    "en": {
        "bullets": "Bullet points", "image": "Photo with a statement", "two_columns": "Two columns",
        "cards": "Cards", "stats": "Key numbers", "chart": "Chart", "quote": "Quote",
        "statement": "Key statement", "timeline": "Timeline", "table": "Table", "agenda": "Agenda",
        "section": "Section divider", "closing": "Closing takeaways",
    },
    "ru": {
        "bullets": "Пункты", "image": "Фото с подписью", "two_columns": "Две колонки",
        "cards": "Карточки", "stats": "Ключевые цифры", "chart": "Диаграмма", "quote": "Цитата",
        "statement": "Ключевая мысль", "timeline": "Хронология", "table": "Таблица", "agenda": "Содержание",
        "section": "Разделитель", "closing": "Итоги",
    },
}

EDIT_HINTS = {
    "en": {
        "bullets": "One point per line.",
        "closing": "One takeaway per line.",
        "agenda": "One part per line.",
        "cards": "One card per line: Heading — text",
        "stats": "One figure per line: 73% — what it means",
        "timeline": "One step per line: 1969 — what happened",
        "two_columns": "# Column heading, then its points. A blank line between the two columns.",
        "table": "Cells separated by |. The first line holds the headers.",
        "quote": "The quotation.",
        "chart": "The insight shown next to the chart (optional). Edit the numbers in PowerPoint.",
    },
    "ru": {
        "bullets": "Один пункт на строку.",
        "closing": "Один вывод на строку.",
        "agenda": "Одна часть на строку.",
        "cards": "Одна карточка на строку: Заголовок — текст",
        "stats": "Одна цифра на строку: 73% — что она значит",
        "timeline": "Один этап на строку: 1969 — что произошло",
        "two_columns": "# Заголовок колонки, затем её пункты. Между колонками — пустая строка.",
        "table": "Ячейки через |. В первой строке — заголовки столбцов.",
        "quote": "Текст цитаты.",
        "chart": "Вывод рядом с диаграммой (необязательно). Числа правятся в PowerPoint.",
    },
}


def pick(table, lang, key, default=None):
    """A translated name from one of the tables above, falling back to English or the key."""
    return table.get(lang, {}).get(key) or table.get("en", {}).get(key) or default or key
