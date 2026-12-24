# Как поставить Лилу в другую нейросеть

Установка для Claude описана в [README](README.md#установка-для-claude). Здесь — всё остальное.

Шаги сверены с официальной документацией в декабре 2026 года. Пробные партии проводились только на моделях Claude; на другой нейросети проверьте первые ходы по [доске](skills/leela/references/board.md).

## Самый простой способ

1. Откройте [`universal/leela.md`](universal/leela.md) и нажмите «Copy raw file» справа над текстом.
2. Вставьте текст первым сообщением в новый чат любой нейросети.
3. Она спросит ваше Намерение и попросит бросить кубик.

Если сообщение слишком длинное, приложите тот же файл и напишите: «Прочитай файл и веди игру по нему».

Подойдёт обычный кубик или любой генератор чисел от 1 до 6. Если нейросеть действительно умеет запускать код, она бросит сама.

**Как продолжить партию.** В каждом ответе есть блок «Ход N». Скопируйте последний, откройте новый чат, вставьте инструкцию и этот блок.

## Какой файл брать

| Файл | Когда |
|---|---|
| [`universal/leela.md`](universal/leela.md) | всё в одном: ведение, правила, доска. Около 16 500 знаков |
| [`universal/leela-short.md`](universal/leela-short.md) + [`board.md`](skills/leela/references/board.md) и [`rules.md`](skills/leela/references/rules.md) | поле инструкции не вмещает полный текст, но к проекту можно приложить файлы. Инструкция короче 8000 знаков |
| папка [`skills/leela`](skills/leela) | нейросеть или программа поддерживает скиллы (`SKILL.md`) |

Чтобы получить папку, нажмите на странице репозитория Code → Download ZIP и распакуйте архив.

## Чаты

Названия кнопок даны по английской справке, в вашей версии они могут отличаться.

### ChatGPT

Подходит любой тариф, нужен [проект](https://help.openai.com/en/articles/10169521-projects-in-chatgpt):

1. В боковой панели наведите на Projects, нажмите «+» и создайте проект «Лила».
2. В проекте откройте «•••» → Project settings и вставьте `leela.md` в поле Instructions.
3. Если текст не помещается, вставьте `leela-short.md`, а `board.md` и `rules.md` добавьте в файлы проекта.
4. Начните в проекте новый чат: «Давай сыграем в Лилу».

Свой GPT сделать уже нельзя: OpenAI [отключила их](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) 11 декабря 2026 года.

На тарифах Business, Enterprise, Healthcare и Edu можно [загрузить скилл](https://help.openai.com/en/articles/20001066-skills-in-chatgpt): Plugins → Skills → Add → Upload from your computer.

### Gemini

Личный аккаунт, 18+. [Скиллы](https://support.google.com/gemini/answer/17094296) заменили Gems:

1. На [gemini.google.com](https://gemini.google.com) откройте Customize → Skills.
2. Нажмите Create → Upload и выберите папку `skills/leela`.
3. Нажмите Create. В чате наберите `/` и выберите `leela`.

В рабочих и учебных аккаунтах Gems [работают до 2027 года](https://support.google.com/gemini/answer/18560919): создайте Gem и вставьте `leela.md` в его инструкцию.

### Mistral Vibe (раньше Le Chat)

1. Рядом с Projects нажмите New Project и создайте проект.
2. Откройте его, в разделе Instructions нажмите Customize и вставьте `leela.md`.

Подробнее о [проектах](https://docs.mistral.ai/vibe/work/web/projects). Если поле не вмещает текст, возьмите короткую инструкцию и приложите два файла через Upload files.

### Perplexity

Инструкция [проекта](https://www.perplexity.ai/help-center/en/articles/10352961-what-are-projects) (раньше Spaces) вмещает до 8000 знаков, поэтому нужен короткий вариант:

1. Наведите на Projects в боковой панели, нажмите «+» и создайте проект.
2. В настройках проекта вставьте `leela-short.md` в инструкцию.
3. Добавьте в проект файлы `board.md` и `rules.md`.

Где есть Perplexity Computer, можно [загрузить скилл](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills): Plugins → Add custom → Upload plugin or skill. Нужен zip, в корне которого лежит `SKILL.md`: заархивируйте содержимое папки `skills/leela`, а не саму папку.

### Grok

Вставьте `leela.md` первым сообщением. В Grok есть и [скиллы](https://grok.com/news/grok-skills): их можно создать, загрузив файл или попросив об этом в чате.

### Алиса (YandexGPT)

Вставьте `leela.md` первым сообщением. Файлом Алиса [принимает](https://alice.yandex.ru/support/ru/assistant/chat/files) DOC, DOCX, PDF и TXT, поэтому переименуйте `leela.md` в `leela.txt`.

Можно сделать и [своего персонажа](https://alice.yandex.ru/support/ru/assistant/chat/characters): Персонажи → Создать своего, текст `leela.md` — в поле «Описание». Лимит поля в справке не указан; если текст не войдёт, играйте в обычном чате. Файлы персонажи не читают, поэтому короткий вариант им не подходит.

Без Алисы Плюс обычный чат хранится 90 дней, диалог с персонажем — 14. Сохраняйте последний блок «Ход N».

### DeepSeek, GigaChat, Qwen

Поля для постоянной инструкции в справке этих чатов мы не нашли. Вставляйте `leela.md` первым сообщением в каждый новый чат.

## Агенты в терминале и редакторе

Большинство читает скиллы из общей папки `~/.agents/skills`:

```bash
git clone https://github.com/friench/leela.git
mkdir -p ~/.agents/skills
cp -r leela/skills/leela ~/.agents/skills/
```

После этого скилл видят:

| Программа | Подробности |
|---|---|
| [Codex](https://learn.chatgpt.com/docs/build-skills) | вызывайте явно: `$leela`. Codex CLI по умолчанию видит только имя скилла, без описания |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | CLI, приложение, режим агента в редакторах |
| [Cursor, теперь Grok Build](https://docs.grok.com/build/agents-window/skills) | наберите `/` и выберите `leela` |
| [Antigravity](https://antigravity.google/docs/skills) | приложение и CLI. Для Antigravity IDE папка другая: `~/.gemini/config/skills` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | для бесплатных аккаунтов и Google One его заменил Antigravity CLI |
| [OpenCode](https://opencode.ai/docs/skills/), [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/), [Mistral Vibe Code](https://docs.mistral.ai/vibe/code/cli/skills) | дополнительных шагов нет |

Чтобы скилл работал только в одном проекте, положите его в `.agents/skills/` этого проекта.

Если программа читает только `AGENTS.md`, скачайте репозиторий в папку проекта и добавьте в `AGENTS.md` строку:

```
Когда просят сыграть в Лилу, прочитай leela/skills/leela/SKILL.md и веди партию по нему.
```

## Локальные модели

Полный текст занимает около 8000 токенов, и ещё нужно место для самой партии. Ставьте контекст не меньше 16 000 токенов, а лучше 32 000. Маленькие модели чаще путают клетки, сверяйте их ходы с доской.

**Ollama.** На видеокартах до 24 ГБ контекст [по умолчанию 4000 токенов](https://docs.ollama.com/context-length), инструкция в него не войдёт. Задайте свой в Modelfile, вместо `gemma4` укажите вашу модель:

```bash
{ printf 'FROM gemma4\nPARAMETER num_ctx 32768\nSYSTEM """\n'; cat universal/leela.md; printf '"""\n'; } > Modelfile
ollama create leela -f Modelfile
ollama run leela
```

**LM Studio.** Вставьте `leela.md` в System Prompt и сохраните как [пресет](https://lmstudio.ai/docs/app/presets). При загрузке модели увеличьте Context Length.

**Open WebUI.** Workspace → Models → «+», выберите базовую модель и вставьте `leela.md` в [системный промпт](https://docs.openwebui.com/features/models).

## Свой код и API

Передайте `leela.md` системным сообщением. Пример для API, совместимого с OpenAI (такой есть у DeepSeek, Mistral, Qwen, Yandex AI Studio, Ollama и многих других):

```bash
jq -n --rawfile s universal/leela.md --arg m "$MODEL" \
  '{model: $m, messages: [{role: "system", content: $s}, {role: "user", content: "Давай сыграем в Лилу"}]}' |
curl -s "$BASE_URL/chat/completions" -H "Authorization: Bearer $API_KEY" -H "Content-Type: application/json" -d @-
```

В [Responses API](https://developers.openai.com/api/docs/guides/text) у OpenAI для этого есть параметр `instructions`. В [GigaChat API](https://developers.sber.ru/docs/ru/gigachat/api/reference/rest/post-chat) системное сообщение может быть только одно и должно идти первым.

История партии хранится на вашей стороне: передавайте прошлые сообщения или последний блок «Ход N».
