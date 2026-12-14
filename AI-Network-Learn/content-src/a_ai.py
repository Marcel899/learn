from common import art, Q
art("llms","ai-fundamentals","llm.svg",
 code=("python","""# Asking an LLM through an HTTP API (illustrative – endpoint and key are placeholders)
import requests

resp = requests.post(
    "https://api.example.com/v1/messages",
    headers={"Authorization": "Bearer YOUR_API_KEY"},
    json={
        "model": "example-model",
        "max_tokens": 200,
        "temperature": 0.2,
        "messages": [{"role": "user", "content": "Explain DNS in one sentence."}],
    },
)
print(resp.json()["content"])"""),
 related=["neural-networks","tokens","parameters","prompting","rag"],
 en=dict(title="Large Language Models (LLMs)",term="LLM",aliases=["LLM","LLMs","large language model","large language models","language model","language models"],
 short="An AI model that generates text by predicting the next token.",
 simple="<p>An LLM is an extremely well-trained autocomplete. It has read a huge amount of text and learned which word piece usually comes next. Ask it a question and it writes the answer one piece at a time – each piece chosen because it fits best after everything before it.</p>",
 internals="""<ol><li>Your text is split into tokens and each token becomes an embedding vector.</li>
<li>The vectors pass through dozens of transformer layers. In each layer, self-attention lets every token look at every other token to understand context.</li>
<li>The last layer outputs a probability for every possible next token.</li>
<li>One token is sampled (controlled by temperature), appended to the text, and the whole process repeats – this is called autoregressive generation.</li></ol>
<p>All the model’s knowledge lives in its parameters – billions of numbers set during training. During inference those numbers stay fixed.</p>""",
 example="<p>A support chatbot receives “My order hasn’t arrived”. The LLM was never programmed with that sentence – it recognises the pattern from training, writes an empathetic reply and asks for the order number. Combined with function calling it can then look the order up in a real system.</p>",
 mis=["<strong>“The LLM looks answers up in a database.”</strong> No – it generates text from patterns stored in its parameters. Without RAG or tools it has no live data.",
      "<strong>“It understands like a human.”</strong> It is excellent at patterns, but it can still produce a confident hallucination.",
      "<strong>“Bigger is always better.”</strong> Smaller models are faster and cheaper, and with good prompting often good enough."],
 quiz=[Q("What does an LLM fundamentally predict?",["The next token","The next sentence’s truth value","Database rows","Pixels"],0,"An LLM always predicts the next token; long answers are many such predictions in a row."),
       Q("What happens to the parameters during inference?",["They are retrained","They stay fixed","They are deleted","They double"],1,"Parameters change only during training; inference just uses them.")]),
 de=dict(title="Große Sprachmodelle (LLMs)",term="LLM",aliases=["LLM","LLMs","Sprachmodell","Sprachmodelle","Sprachmodells","großes Sprachmodell"],
 short="Ein KI-Modell, das Text erzeugt, indem es den nächsten Token vorhersagt.",
 simple="<p>Ein LLM ist eine extrem gut trainierte Autovervollständigung. Es hat riesige Textmengen gelesen und gelernt, welches Wortstück meist als Nächstes kommt. Stellst du eine Frage, schreibt es die Antwort Stück für Stück – jedes Stück, weil es am besten zu allem davor passt.</p>",
 internals="""<ol><li>Dein Text wird in Tokens zerlegt, jeder Token wird zu einem Embedding-Vektor.</li>
<li>Die Vektoren laufen durch Dutzende Transformer-Schichten. In jeder lässt Self-Attention jeden Token auf jeden anderen schauen, um den Kontext zu verstehen.</li>
<li>Die letzte Schicht gibt für jeden möglichen nächsten Token eine Wahrscheinlichkeit aus.</li>
<li>Ein Token wird gezogen (gesteuert durch die Temperatur), angehängt, und alles wiederholt sich – das nennt man autoregressive Erzeugung.</li></ol>
<p>Das gesamte Wissen steckt in den Parametern – Milliarden Zahlen, die beim Training festgelegt werden. Bei der Inferenz bleiben sie unverändert.</p>""",
 example="<p>Ein Support-Chatbot bekommt „Meine Bestellung ist nicht angekommen“. Das LLM wurde nie auf genau diesen Satz programmiert – es erkennt das Muster aus dem Training, antwortet verständnisvoll und fragt nach der Bestellnummer. Mit Function Calling kann es die Bestellung dann in einem echten System nachschlagen.</p>",
 mis=["<strong>„Das LLM schlägt Antworten in einer Datenbank nach.“</strong> Nein – es erzeugt Text aus Mustern in seinen Parametern. Ohne RAG oder Tools hat es keine aktuellen Daten.",
      "<strong>„Es versteht wie ein Mensch.“</strong> Es ist hervorragend bei Mustern, kann aber trotzdem überzeugt halluzinieren (Halluzination).",
      "<strong>„Größer ist immer besser.“</strong> Kleinere Modelle sind schneller und billiger und mit gutem Prompting oft ausreichend."],
 quiz=[Q("Was sagt ein LLM grundsätzlich vorher?",["Den nächsten Token","Den Wahrheitswert des nächsten Satzes","Datenbankzeilen","Pixel"],0,"Ein LLM sagt immer den nächsten Token vorher; lange Antworten sind viele solcher Vorhersagen hintereinander."),
       Q("Was passiert mit den Parametern bei der Inferenz?",["Sie werden neu trainiert","Sie bleiben unverändert","Sie werden gelöscht","Sie verdoppeln sich"],1,"Parameter ändern sich nur beim Training; Inferenz nutzt sie nur.")]))

art("neural-networks","ai-fundamentals","neural-network.svg",
 code=("python","""import numpy as np

x = np.array([0.5, 0.2, 0.9])          # 3 inputs
W = np.random.randn(4, 3)               # 4 neurons × 3 inputs = 12 weights
b = np.zeros(4)                         # 4 biases

def relu(z):
    return np.maximum(0, z)

hidden = relu(W @ x + b)                # one layer = one matrix multiplication
print(hidden)"""),
 related=["parameters","llms","embeddings","python"],
 en=dict(title="Neural Networks",term="Neural network",aliases=["neural network","neural networks","neural net"],
 short="A web of simple computing units whose connection strengths are learned from data.",
 simple="<p>A neural network is a big web of tiny calculators (neurons). Each one looks at its inputs, decides how much each matters, and passes a number on. Training adjusts those “how much it matters” values until the whole web gives the right answers.</p>",
 internals="""<p>Neurons are arranged in layers: an input layer, several hidden layers and an output layer. Every line in the diagram is a weight. Each neuron computes</p>
<p><code>output = activation(w₁·x₁ + w₂·x₂ + … + b)</code></p>
<p>with a bias <code>b</code> and an activation function such as ReLU. A whole layer is one matrix multiplication, which is why GPUs are so useful.</p>
<p>Learning: a forward pass makes a prediction, a loss function measures the error, backpropagation computes how each weight contributed, and gradient descent nudges every weight a little. Repeat millions of times.</p>""",
 example="<p>Handwritten digit recognition: 784 input neurons receive the pixels of a 28×28 image, hidden layers detect strokes and loops, and 10 output neurons give a probability for each digit 0–9.</p>",
 mis=["<strong>“It works like a brain.”</strong> It is loosely inspired by brains, but it is really just a lot of multiplication and addition.",
      "<strong>“More layers always help.”</strong> Deeper networks need more data and compute and can overfit.",
      "<strong>“You can read what each neuron does.”</strong> Usually not – knowledge is spread across many weights."],
 quiz=[Q("A fully connected layer has 4 inputs and 3 neurons. How many weights?",["7","12","3","64"],1,"Each of the 3 neurons has 4 weights: 3 × 4 = 12 (plus 3 biases)."),
       Q("Why are activation functions needed?",["To speed up downloads","Without them all layers collapse into one linear function","To store data","To encrypt weights"],1,"Linear steps stacked together are still linear; non-linear activation functions let the network learn complex patterns.")]),
 de=dict(title="Neuronale Netze",term="Neuronales Netz",aliases=["neuronales Netz","neuronale Netz","neuronale Netze","neuronalen Netze","neuronalen Netzes","neuronalen Netzen"],
 short="Ein Netz einfacher Recheneinheiten, deren Verbindungsstärken aus Daten gelernt werden.",
 simple="<p>Ein neuronales Netz ist ein großes Netz winziger Rechner (Neuronen). Jedes schaut auf seine Eingaben, entscheidet, wie wichtig jede ist, und gibt eine Zahl weiter. Training stellt diese „wie wichtig“-Werte ein, bis das ganze Netz die richtigen Antworten liefert.</p>",
 internals="""<p>Neuronen sind in Schichten angeordnet: Eingabeschicht, mehrere versteckte Schichten und Ausgabeschicht. Jede Linie im Diagramm ist ein Gewicht. Jedes Neuron berechnet</p>
<p><code>Ausgabe = Aktivierung(w₁·x₁ + w₂·x₂ + … + b)</code></p>
<p>mit einem Bias <code>b</code> und einer Aktivierungsfunktion wie ReLU. Eine ganze Schicht ist eine Matrixmultiplikation – deshalb sind GPUs so nützlich.</p>
<p>Lernen: Ein Vorwärtsdurchlauf macht eine Vorhersage, eine Verlustfunktion misst den Fehler, Backpropagation berechnet den Beitrag jedes Gewichts, und Gradientenabstieg verschiebt jedes Gewicht ein wenig. Millionenfach wiederholen.</p>""",
 example="<p>Handschrift-Ziffernerkennung: 784 Eingabeneuronen bekommen die Pixel eines 28×28-Bildes, versteckte Schichten erkennen Striche und Schleifen, und 10 Ausgabeneuronen liefern eine Wahrscheinlichkeit für jede Ziffer 0–9.</p>",
 mis=["<strong>„Es funktioniert wie ein Gehirn.“</strong> Es ist nur lose vom Gehirn inspiriert – eigentlich sind es sehr viele Multiplikationen und Additionen.",
      "<strong>„Mehr Schichten helfen immer.“</strong> Tiefere Netze brauchen mehr Daten und Rechenleistung und können überanpassen.",
      "<strong>„Man kann ablesen, was jedes Neuron tut.“</strong> Meist nicht – Wissen ist über viele Gewichte verteilt."],
 quiz=[Q("Eine vollständig verbundene Schicht hat 4 Eingaben und 3 Neuronen. Wie viele Gewichte?",["7","12","3","64"],1,"Jedes der 3 Neuronen hat 4 Gewichte: 3 × 4 = 12 (plus 3 Biases)."),
       Q("Warum braucht man Aktivierungsfunktionen?",["Um Downloads zu beschleunigen","Ohne sie fallen alle Schichten zu einer linearen Funktion zusammen","Um Daten zu speichern","Um Gewichte zu verschlüsseln"],1,"Lineare Schritte hintereinander bleiben linear; nichtlineare Aktivierungsfunktionen erlauben komplexe Muster.")]))

art("tokens","ai-fundamentals",("flow",["\"unbelievable\"","un · believ · able","IDs 403 · 7891 · 481","embedding vectors"]),
 code=("python","""# Very simplified tokenizer: greedy longest match against a tiny vocabulary
vocab = {"un": 403, "believ": 7891, "able": 481, "the": 5, " ": 1}

def tokenize(text):
    ids, i = [], 0
    while i < len(text):
        for size in range(len(text) - i, 0, -1):
            piece = text[i:i + size]
            if piece in vocab:
                ids.append(vocab[piece]); i += size; break
        else:
            raise ValueError(f"unknown character {text[i]!r}")
    return ids

print(tokenize("unbelievable"))   # [403, 7891, 481]"""),
 related=["llms","embeddings","parameters","prompting"],
 en=dict(title="Tokens",term="Token",aliases=["token","tokens","tokenizer","tokenizers","tokenization"],
 short="A small piece of text – often part of a word – that a language model works with.",
 simple="<p>LLMs don’t read letters or whole words – they read tokens, small chunks of text like <code>un</code>, <code>believ</code>, <code>able</code>. Every token has a number. The model only ever sees and produces these numbers.</p>",
 internals="""<p>A tokenizer is built before training, usually with Byte-Pair Encoding (BPE): start with single characters and repeatedly merge the most frequent neighbouring pair into a new token, until the vocabulary has e.g. 50,000–200,000 entries.</p>
<p>Common words become one token, rare words are split into several. Each token ID is then looked up in an embedding table to get its vector.</p>
<p>Rule of thumb: 1 token ≈ ¾ English word. German and code usually need more tokens per word.</p>""",
 example="<p>API pricing and the context window are counted in tokens. A 1,500-word English essay is roughly 2,000 tokens – if a model’s limit is 8,000 tokens, prompt plus answer must stay below that.</p>",
 mis=["<strong>“One token = one word.”</strong> Often a word is split into several tokens; spaces and punctuation count too.",
      "<strong>“The model sees letters.”</strong> It sees token IDs – which is why counting letters in a word is surprisingly hard for LLMs.",
      "<strong>“All languages cost the same.”</strong> Languages underrepresented in the tokenizer need more tokens for the same meaning."],
 quiz=[Q("What does a tokenizer output?",["Images","A list of token IDs","SQL queries","IP addresses"],1,"A tokenizer turns text into a list of integer token IDs."),
       Q("Roughly how many tokens is 300 English words?",["About 40","About 400","About 3,000","Exactly 300"],1,"1 token ≈ ¾ word, so 300 words ≈ 400 tokens.")]),
 de=dict(title="Tokens",term="Token",aliases=["Token","Tokens","Tokenizer","Tokenisierung"],
 short="Ein kleines Textstück – oft ein Wortteil –, mit dem ein Sprachmodell arbeitet.",
 simple="<p>LLMs lesen keine Buchstaben oder ganzen Wörter, sondern Tokens – kleine Textstücke wie <code>un</code>, <code>glaub</code>, <code>lich</code>. Jedes Token hat eine Nummer. Das Modell sieht und erzeugt nur diese Nummern.</p>",
 internals="""<p>Ein Tokenizer wird vor dem Training gebaut, meist mit Byte-Pair-Encoding (BPE): Man startet mit einzelnen Zeichen und verschmilzt immer wieder das häufigste benachbarte Paar zu einem neuen Token, bis das Vokabular z. B. 50.000–200.000 Einträge hat.</p>
<p>Häufige Wörter werden ein Token, seltene in mehrere zerlegt. Jede Token-ID wird dann in einer Embedding-Tabelle nachgeschlagen, um ihren Vektor zu bekommen.</p>
<p>Faustregel: 1 Token ≈ ¾ englisches Wort. Deutsch und Code brauchen meist mehr Tokens pro Wort.</p>""",
 example="<p>API-Preise und das Kontextfenster werden in Tokens gezählt. Ein englischer Aufsatz mit 1.500 Wörtern hat etwa 2.000 Tokens – liegt das Limit bei 8.000 Tokens, müssen Prompt und Antwort darunter bleiben.</p>",
 mis=["<strong>„Ein Token = ein Wort.“</strong> Oft wird ein Wort in mehrere Tokens zerlegt; Leerzeichen und Satzzeichen zählen mit.",
      "<strong>„Das Modell sieht Buchstaben.“</strong> Es sieht Token-IDs – deshalb ist Buchstabenzählen für LLMs überraschend schwer.",
      "<strong>„Alle Sprachen kosten gleich viel.“</strong> Im Tokenizer unterrepräsentierte Sprachen brauchen mehr Tokens für dieselbe Bedeutung."],
 quiz=[Q("Was gibt ein Tokenizer aus?",["Bilder","Eine Liste von Token-IDs","SQL-Abfragen","IP-Adressen"],1,"Ein Tokenizer verwandelt Text in eine Liste ganzzahliger Token-IDs."),
       Q("Etwa wie viele Tokens sind 300 englische Wörter?",["Etwa 40","Etwa 400","Etwa 3.000","Genau 300"],1,"1 Token ≈ ¾ Wort, also 300 Wörter ≈ 400 Tokens.")]))

art("parameters","ai-fundamentals",("flow",["input x","× weight w","+ bias b","activation","output"]),
 code=("python","""# Counting parameters of a tiny 2-layer network
layers = [784, 128, 10]          # input, hidden, output sizes

total = 0
for n_in, n_out in zip(layers, layers[1:]):
    weights = n_in * n_out
    biases = n_out
    total += weights + biases
    print(f"{n_in}→{n_out}: {weights} weights + {biases} biases")

print("total parameters:", total)   # 101,770"""),
 related=["neural-networks","llms","tokens"],
 en=dict(title="Parameters",term="Parameter",aliases=["parameter","parameters"],
 short="The learned numbers (weights and biases) inside a model.",
 simple="<p>Parameters are the model’s adjustable knobs. Before training they are random; training turns each knob a tiny bit, billions of times, until the model gives good answers. When people say “a 70B model”, they mean 70 billion of these knobs.</p>",
 internals="""<p>In a neural network the parameters are the weights of every connection and the bias of every neuron. In an LLM they also include the embedding table and the attention matrices of the transformer.</p>
<p>Training uses a loss function to measure error and backpropagation plus gradient descent to update every parameter. Each parameter is stored as a floating-point number – 2 bytes in 16-bit precision, so a 7B model needs about 14 GB just for its weights.</p>""",
 example="<p>Running a 7-billion-parameter model on a laptop: in 16-bit it needs ~14 GB of memory. “Quantizing” it to 4 bits shrinks it to ~4 GB, so it fits on a normal GPU – at a small cost in quality.</p>",
 mis=["<strong>“Parameters store the training texts.”</strong> They store patterns, not copies of documents.",
      "<strong>“Parameters = settings like temperature.”</strong> Temperature is a setting you choose at inference; parameters are learned.",
      "<strong>“More parameters always means smarter.”</strong> Data quality and training matter just as much."],
 quiz=[Q("What are parameters?",["User settings","Learned weights and biases","Number of users","API keys"],1,"Parameters are the learned weights and biases."),
       Q("About how much memory do a 7B model’s weights need in 16-bit?",["14 MB","14 GB","1.4 TB","7 KB"],1,"7 billion × 2 bytes ≈ 14 GB.")]),
 de=dict(title="Parameter",term="Parameter",aliases=["Parameter","Parametern","Parameters"],
 short="Die gelernten Zahlen (Gewichte und Biases) in einem Modell.",
 simple="<p>Parameter sind die verstellbaren Regler des Modells. Vor dem Training sind sie zufällig; das Training dreht jeden Regler milliardenfach ein kleines Stück, bis das Modell gute Antworten gibt. „Ein 70B-Modell“ heißt: 70 Milliarden solcher Regler.</p>",
 internals="""<p>In einem neuronalen Netz sind die Parameter die Gewichte aller Verbindungen und die Biases aller Neuronen. Bei einem LLM gehören auch die Embedding-Tabelle und die Attention-Matrizen des Transformers dazu.</p>
<p>Training misst den Fehler mit einer Verlustfunktion und aktualisiert jeden Parameter per Backpropagation und Gradientenabstieg. Jeder Parameter ist eine Gleitkommazahl – 2 Byte bei 16 Bit, ein 7B-Modell braucht also etwa 14 GB nur für die Gewichte.</p>""",
 example="<p>Ein 7-Milliarden-Parameter-Modell auf dem Laptop: In 16 Bit braucht es ~14 GB Speicher. „Quantisiert“ auf 4 Bit schrumpft es auf ~4 GB und passt auf eine normale GPU – bei leichtem Qualitätsverlust.</p>",
 mis=["<strong>„Parameter speichern die Trainingstexte.“</strong> Sie speichern Muster, keine Kopien von Dokumenten.",
      "<strong>„Parameter = Einstellungen wie die Temperatur.“</strong> Die Temperatur wählst du bei der Inferenz; Parameter werden gelernt.",
      "<strong>„Mehr Parameter heißt immer klüger.“</strong> Datenqualität und Training zählen genauso."],
 quiz=[Q("Was sind Parameter?",["Nutzereinstellungen","Gelernte Gewichte und Biases","Anzahl der Nutzer","API-Schlüssel"],1,"Parameter sind die gelernten Gewichte und Biases."),
       Q("Wie viel Speicher brauchen die Gewichte eines 7B-Modells in 16 Bit ungefähr?",["14 MB","14 GB","1,4 TB","7 KB"],1,"7 Milliarden × 2 Byte ≈ 14 GB.")]))
