from common import art, Q
art("apis","ai-development",("flow",["Your app","API request (HTTP + key)","Service","JSON response"]),
 code=("bash","""# Calling a (fictional) weather API with curl
curl -s "https://api.example.com/v1/weather?city=Berlin" \\
  -H "Authorization: Bearer YOUR_API_KEY" \\
  -H "Accept: application/json"

# Response
# {"city": "Berlin", "temp_c": 4.5, "condition": "cloudy"}"""),
 related=["rest-apis","json","http","function-calling","authentication"],
 en=dict(title="APIs",term="API",aliases=["API","APIs","application programming interface"],
 short="A defined way for one program to use another program’s features or data.",
 simple="<p>An API is like a waiter’s menu: it lists what you can order and how to ask for it. You don’t need to know how the kitchen works – you send a request in the agreed format and get a response back.</p>",
 internals="""<p>Most web APIs work over HTTP. The provider publishes endpoints (URLs such as <code>/v1/weather</code>), which HTTP methods they accept, which parameters and headers are required, and what the response looks like – usually JSON.</p>
<p>Access is controlled with an API key or an OAuth token sent in the <code>Authorization</code> header. Providers enforce rate limits (e.g. 60 requests per minute) and return status codes like <code>429 Too Many Requests</code> when you exceed them.</p>
<p>A common style is REST; others are GraphQL and gRPC.</p>""",
 example="<p>A travel app shows weather, maps and flight prices – but builds none of them itself. It calls a weather API, a maps API and an airline API and combines the results on one screen. AI apps do the same with LLM APIs.</p>",
 mis=["<strong>“API = website.”</strong> A website is for humans; an API is for programs and returns raw data.",
      "<strong>“An API key is fine to put in frontend code.”</strong> Anyone can read it there – keep keys on the server.",
      "<strong>“All APIs are REST.”</strong> REST is common, but GraphQL, gRPC and others exist."],
 quiz=[Q("Where should an API key usually be kept?",["In public JavaScript","On the server / in environment variables","In the URL of a shared link","In a public GitHub repo"],1,"Keys must stay secret – on the server or in environment variables."),
       Q("What does status 429 mean?",["Created","Too many requests (rate limit)","Not found","Server error"],1,"429 means you hit the rate limit.")]),
 de=dict(title="APIs",term="API",aliases=["API","APIs","Programmierschnittstelle","Schnittstelle"],
 short="Ein festgelegter Weg, wie ein Programm Funktionen oder Daten eines anderen nutzt.",
 simple="<p>Eine API ist wie die Speisekarte im Restaurant: Sie zeigt, was du bestellen kannst und wie. Wie die Küche arbeitet, musst du nicht wissen – du schickst eine Anfrage im vereinbarten Format und bekommst eine Antwort.</p>",
 internals="""<p>Die meisten Web-APIs laufen über HTTP. Der Anbieter veröffentlicht Endpunkte (URLs wie <code>/v1/weather</code>), welche HTTP-Methoden sie annehmen, welche Parameter und Header nötig sind und wie die Antwort aussieht – meist JSON.</p>
<p>Zugriff wird mit einem API-Schlüssel oder einem OAuth-Token im <code>Authorization</code>-Header geregelt. Anbieter setzen Rate-Limits (z. B. 60 Anfragen pro Minute) und antworten bei Überschreitung mit Statuscodes wie <code>429 Too Many Requests</code>.</p>
<p>Ein verbreiteter Stil ist REST; andere sind GraphQL und gRPC.</p>""",
 example="<p>Eine Reise-App zeigt Wetter, Karten und Flugpreise – baut aber nichts davon selbst. Sie ruft eine Wetter-API, eine Karten-API und eine Airline-API auf und kombiniert die Ergebnisse. KI-Apps machen dasselbe mit LLM-APIs.</p>",
 mis=["<strong>„API = Website.“</strong> Eine Website ist für Menschen; eine API ist für Programme und liefert Rohdaten.",
      "<strong>„Ein API-Schlüssel darf in den Frontend-Code.“</strong> Dort kann ihn jeder lesen – Schlüssel gehören auf den Server.",
      "<strong>„Alle APIs sind REST.“</strong> REST ist verbreitet, aber es gibt GraphQL, gRPC und mehr."],
 quiz=[Q("Wo sollte ein API-Schlüssel normalerweise liegen?",["In öffentlichem JavaScript","Auf dem Server / in Umgebungsvariablen","In einem geteilten Link","In einem öffentlichen GitHub-Repo"],1,"Schlüssel müssen geheim bleiben – auf dem Server oder in Umgebungsvariablen."),
       Q("Was bedeutet Statuscode 429?",["Erstellt","Zu viele Anfragen (Rate-Limit)","Nicht gefunden","Serverfehler"],1,"429 heißt: Rate-Limit erreicht.")]))

art("prompting","ai-development",("stack",["System prompt: role, rules, format","Context: documents, examples","User question","→ model answer"]),
 code=("text","""SYSTEM:
You are a networking tutor for beginners. Answer in at most 3 sentences.
If you are not sure, say so. Use one everyday analogy.

EXAMPLE
User: What is a port?
Assistant: A port is like an apartment number: the IP address finds the
building, the port finds the right door. Web servers usually live at 443.

USER:
What is DNS?"""),
 related=["llms","function-calling","rag","tokens"],
 en=dict(title="Prompting",term="Prompt",aliases=["prompt","prompts","prompting","prompt engineering","system prompt","few-shot"],
 short="Writing the input to an LLM so it produces the result you want.",
 simple="<p>A prompt is the instruction you give an LLM. Clear prompts get better answers – just like a clear task description for a new colleague: who you are, what you need, in which format, with an example.</p>",
 internals="""<p>The model only sees one long sequence of tokens: system prompt + conversation + your message. It continues that text as plausibly as possible. Good prompts therefore make the desired answer the most likely continuation:</p>
<ul><li><strong>Role & goal</strong> in the system prompt (“You are a tutor…”).</li>
<li><strong>Context</strong>: paste the relevant facts or documents (that is what RAG automates).</li>
<li><strong>Few-shot examples</strong> showing input → desired output.</li>
<li><strong>Format</strong>: “Answer as JSON with keys …”.</li>
<li><strong>Room to think</strong>: asking for step-by-step reasoning improves multi-step tasks.</li></ul>
<p>Everything counts against the context window.</p>""",
 example="<p>“Summarise this” gives a vague result. “Summarise this support ticket in 3 bullet points for a technician; include product, error code and what the customer already tried” gives a usable one.</p>",
 mis=["<strong>“There are magic words.”</strong> Clarity and context matter far more than tricks.",
      "<strong>“Longer is always better.”</strong> Irrelevant text distracts the model and costs tokens.",
      "<strong>“A good prompt prevents all mistakes.”</strong> It reduces hallucination but doesn’t eliminate it – verify important facts."],
 quiz=[Q("What are few-shot examples?",["Short API keys","Example inputs with desired outputs inside the prompt","Fast GPUs","Small models"],1,"Few-shot examples show the model the pattern you want."),
       Q("Where do you usually put the model’s role and rules?",["In the system prompt","In the DNS record","In the firewall","In the token ID"],0,"The system prompt sets role, rules and format.")]),
 de=dict(title="Prompting",term="Prompt",aliases=["Prompt","Prompts","Prompting","Prompt Engineering","Systemprompt","System-Prompt","Few-Shot"],
 short="Die Eingabe für ein LLM so formulieren, dass das gewünschte Ergebnis entsteht.",
 simple="<p>Ein Prompt ist die Anweisung an ein LLM. Klare Prompts bringen bessere Antworten – wie eine klare Aufgabenbeschreibung für eine neue Kollegin: wer du bist, was du brauchst, in welchem Format, mit Beispiel.</p>",
 internals="""<p>Das Modell sieht nur eine lange Folge von Tokens: Systemprompt + Gespräch + deine Nachricht. Es setzt diesen Text so plausibel wie möglich fort. Gute Prompts machen die gewünschte Antwort zur wahrscheinlichsten Fortsetzung:</p>
<ul><li><strong>Rolle & Ziel</strong> im Systemprompt („Du bist Tutor …“).</li>
<li><strong>Kontext</strong>: relevante Fakten oder Dokumente einfügen (genau das automatisiert RAG).</li>
<li><strong>Few-Shot-Beispiele</strong>: Eingabe → gewünschte Ausgabe.</li>
<li><strong>Format</strong>: „Antworte als JSON mit den Schlüsseln …“.</li>
<li><strong>Raum zum Denken</strong>: Schritt-für-Schritt-Begründung verbessert mehrstufige Aufgaben.</li></ul>
<p>Alles zählt gegen das Kontextfenster.</p>""",
 example="<p>„Fass das zusammen“ liefert etwas Vages. „Fass dieses Support-Ticket in 3 Stichpunkten für einen Techniker zusammen; nenne Produkt, Fehlercode und was der Kunde schon versucht hat“ liefert etwas Brauchbares.</p>",
 mis=["<strong>„Es gibt Zauberwörter.“</strong> Klarheit und Kontext zählen viel mehr als Tricks.",
      "<strong>„Länger ist immer besser.“</strong> Irrelevanter Text lenkt ab und kostet Tokens.",
      "<strong>„Ein guter Prompt verhindert alle Fehler.“</strong> Er senkt Halluzinationen (Halluzination), beseitigt sie aber nicht – Wichtiges prüfen."],
 quiz=[Q("Was sind Few-Shot-Beispiele?",["Kurze API-Schlüssel","Beispiel-Eingaben mit gewünschter Ausgabe im Prompt","Schnelle GPUs","Kleine Modelle"],1,"Few-Shot-Beispiele zeigen dem Modell das gewünschte Muster."),
       Q("Wohin gehören meist Rolle und Regeln des Modells?",["In den Systemprompt","In den DNS-Eintrag","In die Firewall","In die Token-ID"],0,"Der Systemprompt legt Rolle, Regeln und Format fest.")]))

art("function-calling","ai-development",("flow",["User question","LLM","tool call {JSON}","your code runs it","result → LLM → answer"]),
 code=("json","""// 1. You describe a tool to the model (JSON Schema)
{
  "name": "get_weather",
  "description": "Current weather for a city",
  "input_schema": {
    "type": "object",
    "properties": { "city": { "type": "string" } },
    "required": ["city"]
  }
}

// 2. The model answers with a tool call instead of text
{ "type": "tool_use", "name": "get_weather", "input": { "city": "Berlin" } }

// 3. Your code runs it and sends the result back
{ "type": "tool_result", "content": "{\\"temp_c\\": 4.5, \\"condition\\": \\"cloudy\\"}" }"""),
 related=["apis","json","mcp","llms","prompting"],
 en=dict(title="Function Calling (Tool Use)",term="Function calling",aliases=["function calling","tool use","tool call","tool calls","tool calling"],
 short="Letting an LLM request that your code runs a specific function with given arguments.",
 simple="<p>An LLM can only write text. Function calling lets it say “please run <code>get_weather</code> with city = Berlin”. Your program runs the function, hands the result back, and the model uses it in its answer. The model gets hands – but you decide what those hands may do.</p>",
 internals="""<ol><li>You send the model a list of tools: name, description and a JSON Schema for the arguments.</li>
<li>The model decides whether a tool helps. If yes, it outputs a structured tool call in JSON instead of normal text.</li>
<li>Your code validates the arguments, runs the real function (an API call, a database query …) and returns the result.</li>
<li>The model reads the result and writes the final answer – or calls another tool. Repeating this loop is what makes an AI agent.</li></ol>
<p>The model never executes code itself; your application does, so you control permissions.</p>""",
 example="<p>“Book me a table for two tomorrow at 7” → the model calls <code>check_availability</code>, then <code>create_reservation</code>, then confirms in plain language. The booking system itself is a normal REST API.</p>",
 mis=["<strong>“The model runs the function.”</strong> It only <em>requests</em> it; your code runs it.",
      "<strong>“Tool arguments are always valid.”</strong> Always validate – the model can produce wrong or malicious arguments (prompt injection).",
      "<strong>“Function calling needs a special model API.”</strong> It is structured JSON on top of normal LLM APIs; MCP standardises how tools are offered."],
 quiz=[Q("Who actually executes the function in function calling?",["The LLM","Your application code","The DNS server","The user’s browser cache"],1,"The model only outputs a structured request; your code executes it."),
       Q("How are a tool’s arguments usually described to the model?",["With a JSON Schema","With an SQL table","With a TLS certificate","With a Dockerfile"],0,"Tools are described with name, description and a JSON Schema.")]),
 de=dict(title="Function Calling (Tool Use)",term="Function Calling",aliases=["Function Calling","Funktionsaufruf","Funktionsaufrufe","Tool Use","Tool-Aufruf","Tool-Aufrufe","Toolaufruf"],
 short="Ein LLM darf anfordern, dass dein Code eine bestimmte Funktion mit Argumenten ausführt.",
 simple="<p>Ein LLM kann nur Text schreiben. Mit Function Calling kann es sagen: „Bitte führe <code>get_weather</code> mit Stadt = Berlin aus.“ Dein Programm führt die Funktion aus, gibt das Ergebnis zurück, und das Modell nutzt es in der Antwort. Das Modell bekommt Hände – aber du bestimmst, was sie dürfen.</p>",
 internals="""<ol><li>Du schickst dem Modell eine Liste von Tools: Name, Beschreibung und ein JSON Schema für die Argumente.</li>
<li>Das Modell entscheidet, ob ein Tool hilft. Wenn ja, gibt es statt Text einen strukturierten Tool-Aufruf in JSON aus.</li>
<li>Dein Code prüft die Argumente, führt die echte Funktion aus (API-Aufruf, Datenbankabfrage …) und gibt das Ergebnis zurück.</li>
<li>Das Modell liest das Ergebnis und schreibt die Antwort – oder ruft ein weiteres Tool. Diese Schleife macht einen KI-Agenten aus.</li></ol>
<p>Das Modell führt nie selbst Code aus; deine Anwendung tut es – so kontrollierst du die Berechtigungen.</p>""",
 example="<p>„Reservier mir morgen um 19 Uhr einen Tisch für zwei“ → das Modell ruft <code>check_availability</code>, dann <code>create_reservation</code> auf und bestätigt in normaler Sprache. Das Buchungssystem selbst ist eine ganz normale REST-API.</p>",
 mis=["<strong>„Das Modell führt die Funktion aus.“</strong> Es <em>fordert</em> sie nur an; dein Code führt sie aus.",
      "<strong>„Tool-Argumente sind immer gültig.“</strong> Immer prüfen – das Modell kann falsche oder bösartige Argumente erzeugen (Prompt-Injection).",
      "<strong>„Dafür braucht man eine Spezial-API.“</strong> Es ist strukturiertes JSON auf normalen LLM-APIs; MCP standardisiert, wie Tools angeboten werden."],
 quiz=[Q("Wer führt beim Function Calling die Funktion tatsächlich aus?",["Das LLM","Dein Anwendungscode","Der DNS-Server","Der Browser-Cache"],1,"Das Modell gibt nur eine strukturierte Anfrage aus; dein Code führt sie aus."),
       Q("Wie werden die Argumente eines Tools meist beschrieben?",["Mit einem JSON Schema","Mit einer SQL-Tabelle","Mit einem TLS-Zertifikat","Mit einem Dockerfile"],0,"Tools werden mit Name, Beschreibung und JSON Schema beschrieben.")]))
