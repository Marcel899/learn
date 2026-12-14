from common import art, Q
art("mcp","ai-infrastructure",("flow",["AI app (MCP client)","MCP protocol (JSON-RPC)","MCP server: files","MCP server: GitHub","MCP server: database"]),
 code=("json","""// Claude Desktop-style config: start two local MCP servers
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/home/me/notes"]
    },
    "sqlite": {
      "command": "uvx",
      "args": ["mcp-server-sqlite", "--db-path", "shop.db"]
    }
  }
}"""),
 related=["function-calling","apis","json","rag"],
 en=dict(title="MCP (Model Context Protocol)",term="MCP",aliases=["MCP","Model Context Protocol","MCP server","MCP servers","MCP client"],
 short="An open standard for connecting AI apps to tools and data sources.",
 simple="<p>MCP is like USB-C for AI: instead of every AI app building its own connector for every service, a service offers one MCP server and every MCP-capable app can plug into it.</p>",
 internals="""<p>MCP has three roles: the <strong>host</strong> (the AI app, e.g. a chat or IDE), the <strong>client</strong> inside the host, and <strong>servers</strong> that expose capabilities. They talk JSON-RPC messages over stdio (local process) or HTTP (remote).</p>
<p>A server can offer:</p>
<ul><li><strong>Tools</strong> – functions the model may call (function calling).</li>
<li><strong>Resources</strong> – data the app can read (files, database rows).</li>
<li><strong>Prompts</strong> – reusable prompt templates.</li></ul>
<p>On connect, the client asks the server what it offers (<code>tools/list</code>) and passes those tool descriptions to the LLM. When the model calls a tool, the client sends <code>tools/call</code> to the server and returns the result. Remote servers use OAuth for authentication.</p>""",
 example="<p>A developer connects their AI assistant to a GitHub MCP server and a database MCP server. Now they can ask “Which open issues mention the checkout bug, and how many orders failed yesterday?” – the assistant calls both servers and combines the answers.</p>",
 mis=["<strong>“MCP is an AI model.”</strong> It is a protocol – plumbing between apps and tools.",
      "<strong>“MCP replaces APIs.”</strong> MCP servers usually wrap existing APIs.",
      "<strong>“Any MCP server is safe to install.”</strong> A server runs code and gets access to your data – only use trusted ones."],
 quiz=[Q("What is MCP best compared to?",["A GPU","A universal connector (like USB-C) for AI tools","A firewall rule","A DNS record"],1,"MCP standardises how AI apps connect to tools and data."),
       Q("Which message lists a server’s tools?",["tools/list","GET /index.html","SYN-ACK","SELECT * FROM tools"],0,"The client calls tools/list to discover available tools.")]),
 de=dict(title="MCP (Model Context Protocol)",term="MCP",aliases=["MCP","Model Context Protocol","MCP-Server","MCP-Client"],
 short="Ein offener Standard, um KI-Apps mit Tools und Datenquellen zu verbinden.",
 simple="<p>MCP ist wie USB-C für KI: Statt dass jede KI-App für jeden Dienst einen eigenen Anschluss baut, bietet ein Dienst einen MCP-Server an, und jede MCP-fähige App kann sich einstecken.</p>",
 internals="""<p>MCP hat drei Rollen: den <strong>Host</strong> (die KI-App, z. B. Chat oder IDE), den <strong>Client</strong> im Host und <strong>Server</strong>, die Fähigkeiten anbieten. Sie tauschen JSON-RPC-Nachrichten über stdio (lokaler Prozess) oder HTTP (entfernt) aus.</p>
<p>Ein Server kann anbieten:</p>
<ul><li><strong>Tools</strong> – Funktionen, die das Modell aufrufen darf (Function Calling).</li>
<li><strong>Resources</strong> – Daten, die die App lesen kann (Dateien, Datenbankzeilen).</li>
<li><strong>Prompts</strong> – wiederverwendbare Prompt-Vorlagen.</li></ul>
<p>Beim Verbinden fragt der Client, was der Server anbietet (<code>tools/list</code>), und gibt die Tool-Beschreibungen an das LLM. Ruft das Modell ein Tool auf, sendet der Client <code>tools/call</code> an den Server und gibt das Ergebnis zurück. Entfernte Server nutzen OAuth zur Authentifizierung.</p>""",
 example="<p>Eine Entwicklerin verbindet ihren KI-Assistenten mit einem GitHub-MCP-Server und einem Datenbank-MCP-Server. Nun fragt sie: „Welche offenen Issues erwähnen den Checkout-Fehler, und wie viele Bestellungen sind gestern fehlgeschlagen?“ – der Assistent ruft beide Server auf und kombiniert die Antworten.</p>",
 mis=["<strong>„MCP ist ein KI-Modell.“</strong> Es ist ein Protokoll – die Verkabelung zwischen Apps und Tools.",
      "<strong>„MCP ersetzt APIs.“</strong> MCP-Server verpacken meist bestehende APIs.",
      "<strong>„Jeder MCP-Server ist sicher.“</strong> Ein Server führt Code aus und bekommt Zugriff auf deine Daten – nur vertrauenswürdige nutzen."],
 quiz=[Q("Womit lässt sich MCP am besten vergleichen?",["Mit einer GPU","Mit einem universellen Anschluss (wie USB-C) für KI-Tools","Mit einer Firewall-Regel","Mit einem DNS-Eintrag"],1,"MCP standardisiert, wie KI-Apps sich mit Tools und Daten verbinden."),
       Q("Welche Nachricht listet die Tools eines Servers?",["tools/list","GET /index.html","SYN-ACK","SELECT * FROM tools"],0,"Der Client ruft tools/list auf, um verfügbare Tools zu finden.")]))

art("rag","ai-infrastructure",("flow",["Question","embed + search","top documents","prompt + documents","grounded answer"]),
 code=("python","""# Minimal RAG loop (pseudo-code with a vector database client)
question = "What is our refund policy for damaged items?"

q_vec = embed(question)                                  # 1. embed the question
hits = vector_db.search(q_vec, top_k=3)                  # 2. nearest chunks

context = "\\n\\n".join(h.text for h in hits)
prompt = f\"\"\"Answer using ONLY the context. If it is not there, say so.
Context:
{context}

Question: {question}\"\"\"

answer = llm.generate(prompt)                            # 3. grounded answer
print(answer, [h.source for h in hits])                  # 4. show sources"""),
 related=["embeddings","vector-databases","llms","prompting"],
 en=dict(title="RAG (Retrieval-Augmented Generation)",term="RAG",aliases=["RAG","retrieval-augmented generation","retrieval augmented generation"],
 short="Look up relevant documents first, then let the LLM answer using them.",
 simple="<p>RAG is an open-book exam for an LLM. Before answering, the system searches your documents for the most relevant passages and puts them into the prompt. The model then answers from those passages instead of from memory.</p>",
 internals="""<p><strong>Preparation (indexing):</strong> documents are split into chunks of a few hundred tokens, each chunk is turned into an embedding and stored in a vector database.</p>
<p><strong>At question time:</strong></p>
<ol><li>The question is embedded with the same model.</li>
<li>The vector database returns the chunks with the closest vectors (cosine similarity), often combined with keyword search.</li>
<li>The chunks are inserted into the prompt with an instruction like “answer only from this context”.</li>
<li>The LLM writes the answer, ideally citing its sources.</li></ol>
<p>Quality depends heavily on chunk size, the embedding model and how many results (top-k) you include in the context window.</p>""",
 example="<p>A company chatbot answers “How many vacation days do I get?” by retrieving the right paragraph of the HR handbook – and links to it. When the handbook changes, you re-index the document; no retraining needed.</p>",
 mis=["<strong>“RAG trains the model on my data.”</strong> No – the parameters don’t change; documents are only added to the prompt.",
      "<strong>“RAG eliminates hallucination.”</strong> It reduces it a lot, but bad retrieval still leads to wrong answers.",
      "<strong>“Just put all documents in the prompt.”</strong> They rarely fit the context window, and irrelevant text hurts quality."],
 quiz=[Q("What does RAG change about the model?",["Its parameters","Nothing – it adds retrieved text to the prompt","Its tokenizer","Its GPU"],1,"RAG works at prompt time; the model itself is unchanged."),
       Q("How are relevant chunks usually found?",["Random choice","Comparing embedding vectors","Alphabetical order","By file size"],1,"The question’s embedding is compared with chunk embeddings in a vector database.")]),
 de=dict(title="RAG (Retrieval-Augmented Generation)",term="RAG",aliases=["RAG","Retrieval-Augmented Generation"],
 short="Erst passende Dokumente suchen, dann das LLM damit antworten lassen.",
 simple="<p>RAG ist eine Prüfung mit offenem Buch für ein LLM. Vor der Antwort sucht das System in deinen Dokumenten die passendsten Abschnitte und legt sie in den Prompt. Das Modell antwortet dann aus diesen Abschnitten statt aus dem Gedächtnis.</p>",
 internals="""<p><strong>Vorbereitung (Indexierung):</strong> Dokumente werden in Abschnitte (Chunks) von einigen hundert Tokens zerlegt, jeder wird zu einem Embedding und in einer Vektordatenbank gespeichert.</p>
<p><strong>Bei der Frage:</strong></p>
<ol><li>Die Frage wird mit demselben Modell eingebettet.</li>
<li>Die Vektordatenbank liefert die Abschnitte mit den ähnlichsten Vektoren (Kosinus-Ähnlichkeit), oft kombiniert mit Stichwortsuche.</li>
<li>Die Abschnitte kommen in den Prompt, mit einer Anweisung wie „antworte nur aus diesem Kontext“.</li>
<li>Das LLM schreibt die Antwort und nennt idealerweise die Quellen.</li></ol>
<p>Die Qualität hängt stark von Chunk-Größe, Embedding-Modell und der Anzahl der Treffer (Top-k) im Kontextfenster ab.</p>""",
 example="<p>Ein Firmen-Chatbot beantwortet „Wie viele Urlaubstage habe ich?“, indem er den richtigen Absatz des Personalhandbuchs findet – und verlinkt. Ändert sich das Handbuch, wird nur neu indexiert; kein neues Training nötig.</p>",
 mis=["<strong>„RAG trainiert das Modell mit meinen Daten.“</strong> Nein – die Parameter ändern sich nicht; Dokumente landen nur im Prompt.",
      "<strong>„RAG beseitigt Halluzinationen.“</strong> Es senkt sie stark, aber schlechte Suche führt trotzdem zu falschen Antworten (Halluzination).",
      "<strong>„Einfach alle Dokumente in den Prompt.“</strong> Sie passen selten ins Kontextfenster, und Irrelevantes verschlechtert die Qualität."],
 quiz=[Q("Was ändert RAG am Modell?",["Seine Parameter","Nichts – es fügt gefundenen Text in den Prompt ein","Seinen Tokenizer","Seine GPU"],1,"RAG wirkt beim Prompt; das Modell selbst bleibt unverändert."),
       Q("Wie werden passende Abschnitte meist gefunden?",["Zufällig","Durch Vergleich von Embedding-Vektoren","Alphabetisch","Nach Dateigröße"],1,"Das Embedding der Frage wird in einer Vektordatenbank mit den Abschnitts-Embeddings verglichen.")]))

art("embeddings","ai-infrastructure",("flow",["\"cheap flights\"","embedding model","[0.12, −0.48, 0.91, …]","near \"low-cost airfare\""]),
 code=("python","""import numpy as np

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# toy 3-dimensional embeddings (real ones have hundreds to thousands of dimensions)
king   = np.array([0.90, 0.80, 0.10])
queen  = np.array([0.88, 0.82, 0.15])
banana = np.array([0.05, 0.10, 0.95])

print(cosine(king, queen))    # ≈ 0.99 → very similar
print(cosine(king, banana))   # ≈ 0.20 → unrelated"""),
 related=["vector-databases","rag","tokens","neural-networks"],
 en=dict(title="Embeddings",term="Embedding",aliases=["embedding","embeddings","embedding vector","embedding vectors"],
 short="A list of numbers that represents the meaning of text (or images) so similar things are close together.",
 simple="<p>An embedding turns meaning into coordinates. Texts about similar things get similar coordinates – “cheap flights” lands right next to “low-cost airfare”, even though they share no words. Computers can then measure meaning as distance.</p>",
 internals="""<p>An embedding model (a neural network) maps an input to a vector of e.g. 384–3,072 numbers. It is trained so that related pairs (question/answer, caption/image) end up close and unrelated ones far apart.</p>
<p>Closeness is usually measured with cosine similarity: 1 = same direction, 0 = unrelated. Inside LLMs, every token also starts as an embedding that the transformer refines with context.</p>
<p>Embeddings are stored and searched in vector databases, which is the core of RAG and semantic search.</p>""",
 example="<p>An online shop’s search finds “waterproof hiking boots” when the user types “shoes for rainy mountain walks” – keyword search would fail, embedding search succeeds.</p>",
 mis=["<strong>“Each number means something specific.”</strong> Individual dimensions are rarely interpretable; meaning lives in the whole vector.",
      "<strong>“Embeddings from different models are compatible.”</strong> Never mix them – compare only vectors from the same model.",
      "<strong>“Embeddings are the same as tokens.”</strong> Tokens are IDs; embeddings are the vectors those IDs (or whole texts) are mapped to."],
 quiz=[Q("What does a cosine similarity close to 1 mean?",["Very similar meaning","Unrelated","An error","Encrypted text"],0,"Close to 1 = vectors point the same way = similar meaning."),
       Q("Can you compare embeddings from two different models?",["Yes, always","No, only vectors from the same model are comparable","Only on Linux","Only in JSON"],1,"Different models create different vector spaces.")]),
 de=dict(title="Embeddings",term="Embedding",aliases=["Embedding","Embeddings","Embedding-Vektor","Embedding-Vektoren","Einbettung","Einbettungen"],
 short="Eine Zahlenliste, die die Bedeutung von Text (oder Bildern) darstellt, sodass Ähnliches nah beieinander liegt.",
 simple="<p>Ein Embedding verwandelt Bedeutung in Koordinaten. Texte über Ähnliches bekommen ähnliche Koordinaten – „günstige Flüge“ landet direkt neben „billige Flugtickets“, obwohl kein Wort gleich ist. So kann der Computer Bedeutung als Abstand messen.</p>",
 internals="""<p>Ein Embedding-Modell (ein neuronales Netz) bildet eine Eingabe auf einen Vektor mit z. B. 384–3.072 Zahlen ab. Es wird so trainiert, dass zusammengehörige Paare (Frage/Antwort, Bildunterschrift/Bild) nah und Unzusammenhängendes weit entfernt landet.</p>
<p>Nähe misst man meist mit Kosinus-Ähnlichkeit: 1 = gleiche Richtung, 0 = unabhängig. In LLMs beginnt auch jeder Token als Embedding, das der Transformer mit Kontext verfeinert.</p>
<p>Embeddings werden in Vektordatenbanken gespeichert und durchsucht – der Kern von RAG und semantischer Suche.</p>""",
 example="<p>Die Suche eines Onlineshops findet „wasserdichte Wanderschuhe“, wenn jemand „Schuhe für Bergtouren im Regen“ tippt – Stichwortsuche scheitert, Embedding-Suche klappt.</p>",
 mis=["<strong>„Jede Zahl bedeutet etwas Bestimmtes.“</strong> Einzelne Dimensionen sind selten deutbar; die Bedeutung steckt im ganzen Vektor.",
      "<strong>„Embeddings verschiedener Modelle passen zusammen.“</strong> Nie mischen – nur Vektoren desselben Modells vergleichen.",
      "<strong>„Embeddings sind dasselbe wie Tokens.“</strong> Tokens sind IDs; Embeddings sind die Vektoren, auf die diese IDs (oder ganze Texte) abgebildet werden."],
 quiz=[Q("Was bedeutet eine Kosinus-Ähnlichkeit nahe 1?",["Sehr ähnliche Bedeutung","Unabhängig","Ein Fehler","Verschlüsselter Text"],0,"Nahe 1 = Vektoren zeigen in dieselbe Richtung = ähnliche Bedeutung."),
       Q("Kann man Embeddings zweier verschiedener Modelle vergleichen?",["Ja, immer","Nein, nur Vektoren desselben Modells sind vergleichbar","Nur unter Linux","Nur in JSON"],1,"Verschiedene Modelle erzeugen verschiedene Vektorräume.")]))

art("vector-databases","ai-infrastructure",("flow",["documents → vectors","ANN index (e.g. HNSW)","query vector","k nearest results"]),
 code=("sql","""-- PostgreSQL with the pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE docs (
  id        serial PRIMARY KEY,
  content   text,
  embedding vector(384)          -- one embedding per chunk
);

CREATE INDEX ON docs USING hnsw (embedding vector_cosine_ops);

-- 5 chunks closest to the query embedding ($1)
SELECT content, 1 - (embedding <=> $1) AS similarity
FROM docs
ORDER BY embedding <=> $1
LIMIT 5;"""),
 related=["embeddings","rag","sql"],
 en=dict(title="Vector Databases",term="Vector database",aliases=["vector database","vector databases","vector DB","vector store","vector stores"],
 short="A database built to store embeddings and quickly find the most similar ones.",
 simple="<p>A normal database answers “give me the row with id 7”. A vector database answers “give me the 5 items whose meaning is closest to this”. It stores embeddings and is very fast at finding nearest neighbours – among millions of them.</p>",
 internals="""<p>Comparing a query with every stored vector is too slow at scale. Vector databases build an <strong>approximate nearest neighbour (ANN)</strong> index such as HNSW – a layered graph where you hop from rough to fine neighbourhoods – that finds almost-perfect results in milliseconds.</p>
<p>Each vector is stored with metadata (source, date, user) so you can filter (“only documents from 2026”). Similarity is cosine similarity or dot product. Options range from dedicated systems to extensions like pgvector that add vectors to normal SQL databases.</p>""",
 example="<p>A RAG chatbot over 200,000 support articles: each article chunk is stored as a vector. For each question the database returns the 5 closest chunks in ~10 ms, filtered to the customer’s product.</p>",
 mis=["<strong>“It replaces my normal database.”</strong> Usually it complements it – or is just an extension of it.",
      "<strong>“Results are always the exact nearest.”</strong> ANN trades a tiny bit of accuracy for huge speed.",
      "<strong>“It understands text.”</strong> It only compares numbers; the understanding comes from the embedding model."],
 quiz=[Q("What does a vector database mainly do?",["Store passwords","Find the most similar embeddings fast","Resolve domain names","Compile Python"],1,"Its job is fast similarity search over embeddings."),
       Q("What does ANN stand for here?",["Approximate nearest neighbour","Automatic neural network","API name normaliser","Advanced network node"],0,"ANN indexes find approximately nearest vectors very quickly.")]),
 de=dict(title="Vektordatenbanken",term="Vektordatenbank",aliases=["Vektordatenbank","Vektordatenbanken","Vector Store"],
 short="Eine Datenbank, die Embeddings speichert und die ähnlichsten schnell findet.",
 simple="<p>Eine normale Datenbank beantwortet „gib mir die Zeile mit ID 7“. Eine Vektordatenbank beantwortet „gib mir die 5 Einträge, deren Bedeutung dem hier am nächsten ist“. Sie speichert Embeddings und findet sehr schnell die nächsten Nachbarn – unter Millionen.</p>",
 internals="""<p>Eine Anfrage mit jedem gespeicherten Vektor zu vergleichen ist bei großen Mengen zu langsam. Vektordatenbanken bauen einen <strong>Approximate-Nearest-Neighbour-Index (ANN)</strong> wie HNSW – einen geschichteten Graphen, in dem man von groben zu feinen Nachbarschaften springt – und finden fast perfekte Ergebnisse in Millisekunden.</p>
<p>Jeder Vektor wird mit Metadaten (Quelle, Datum, Nutzer) gespeichert, damit man filtern kann („nur Dokumente aus 2026“). Ähnlichkeit ist Kosinus-Ähnlichkeit oder Skalarprodukt. Es gibt eigene Systeme und Erweiterungen wie pgvector für normale SQL-Datenbanken.</p>""",
 example="<p>Ein RAG-Chatbot über 200.000 Support-Artikel: Jeder Abschnitt ist ein Vektor. Pro Frage liefert die Datenbank in ~10 ms die 5 nächsten Abschnitte, gefiltert auf das Produkt des Kunden.</p>",
 mis=["<strong>„Sie ersetzt meine normale Datenbank.“</strong> Meist ergänzt sie sie – oder ist nur eine Erweiterung davon.",
      "<strong>„Ergebnisse sind immer exakt die nächsten.“</strong> ANN tauscht ein wenig Genauigkeit gegen enorme Geschwindigkeit.",
      "<strong>„Sie versteht Text.“</strong> Sie vergleicht nur Zahlen; das Verstehen kommt vom Embedding-Modell."],
 quiz=[Q("Was macht eine Vektordatenbank hauptsächlich?",["Passwörter speichern","Ähnlichste Embeddings schnell finden","Domainnamen auflösen","Python kompilieren"],1,"Ihre Aufgabe ist schnelle Ähnlichkeitssuche über Embeddings."),
       Q("Wofür steht ANN hier?",["Approximate Nearest Neighbour","Automatisches neuronales Netz","API-Namens-Normalisierer","Erweiterter Netzknoten"],0,"ANN-Indizes finden ungefähr nächste Vektoren sehr schnell.")]))
