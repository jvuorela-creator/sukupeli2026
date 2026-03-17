<!DOCTYPE html>
<html lang="fi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kadonnut Esivanhempi - Laajennettu Tutkimus</title>
    <style>
        body { 
            font-family: 'Georgia', serif; 
            background-color: #e9ecef; 
            color: #333; 
            margin: 0; 
            display: flex; 
            justify-content: center; 
            padding: 20px; 
        }
        #game-wrapper { 
            display: flex; 
            max-width: 900px; 
            width: 100%; 
            gap: 20px; 
            flex-wrap: wrap;
        }
        .panel { 
            background: white; 
            padding: 30px; 
            border-radius: 8px; 
            box-shadow: 0 4px 15px rgba(0,0,0,0.1); 
        }
        #story-panel { flex: 2; min-width: 300px; }
        #notebook-panel { 
            flex: 1; 
            min-width: 250px; 
            background-color: #fffdf5; 
            border-left: 5px solid #2c3e50; 
        }
        h1, h2 { color: #2c3e50; margin-top: 0; }
        p { font-size: 1.1em; line-height: 1.6; }
        .button-container { display: flex; flex-direction: column; gap: 10px; margin-top: 20px; }
        button { 
            background-color: #34495e; 
            color: white; 
            border: none; 
            padding: 12px 20px; 
            cursor: pointer; 
            border-radius: 5px; 
            font-size: 1em; 
            text-align: left;
            transition: background-color 0.2s;
        }
        button:hover { background-color: #1a252f; }
        .clue { 
            background: #fdf5e6; 
            border: 1px solid #e0d0b8; 
            padding: 10px; 
            margin-bottom: 10px; 
            border-radius: 4px; 
            font-size: 0.95em; 
        }
        .empty-notebook { color: #7f8c8d; font-style: italic; }
    </style>
</head>
<body>

    <div id="game-wrapper">
        <div id="story-panel" class="panel">
            <h1 id="title">Kadonnut Esivanhempi</h1>
            <p id="story-text">Tavoitteenasi on löytää isoisäsi isoisä, <b>Juho Matinpoika</b>. Perimätiedon mukaan hän asui aikuisena Turussa ja työskenteli seppänä. Mistä aloitat tutkimuksesi?</p>
            
            <div id="choices" class="button-container">
                </div>
        </div>

        <div id="notebook-panel" class="panel">
            <h2>Tutkimusvihko</h2>
            <div id="inventory-list">
                <p class="empty-notebook">Ei vielä johtolankoja.</p>
            </div>
        </div>
    </div>

    <script>
        // Pelaajan keräämät vihjeet
        let inventory = [];

        // Pelin tilakone (tarinan vaiheet)
        const storyNodes = {
            start: {
                text: "Tavoitteenasi on selvittää isoisäsi isoisän, <b>Juho Matinpojan</b>, alkuperä. Perimätiedon mukaan hän asui aikuisena Turussa ja työskenteli seppänä 1800-luvun lopulla. Mistä aloitat tutkimuksesi?",
                choices: [
                    { text: "Etsi Juho Turun rippikirjoista 1880-1890 -luvuilta", target: "turku_rk" },
                    { text: "Haastattele vanhinta elossa olevaa sukulaista", target: "haastattelu" }
                ]
            },
            haastattelu: {
                text: "Tätisi muistelee kuulleensa, että Juho ei ollut paljasjalkainen turkulainen, vaan hän saapui kaupunkiin maaseudulta, mahdollisesti Liedosta tai Paimiosta. Tämä on arvokas suuntaviitta!",
                clue: "Perimätieto: Mahdollinen synnyinpaikka Lieto tai Paimio.",
                choices: [
                    { text: "Siirry tutkimaan Turun rippikirjoja", target: "turku_rk" }
                ]
            },
            turku_rk: {
                text: "Selaat digitaaliarkistosta Turun tuomiokirkkoseurakunnan rippikirjoja. Löydät seppä Juho Matinpojan perheineen. Rippikirjaan on merkitty hänen syntymäaikansa: <b>12.5.1842</b>. Syntymäpaikkaa ei valitettavasti ole selkeästi kirjattu.",
                clue: "Asiakirjatieto (Turun rk): Syntynyt 12.5.1842.",
                choices: [
                    { text: "Tee haku HisKi-tietokannasta tällä syntymäajalla", target: "hiski_haku" },
                    { text: "Selaa kaikkien Varsinais-Suomen pitäjien kastekirjoja vuodelta 1842 yksitellen", target: "hullun_hommaa" }
                ]
            },
            hullun_hommaa: {
                text: "Aloitat kastekirjojen järjestelmällisen kahlaamisen pitäjä kerrallaan. Viikon urakan jälkeen silmiäsi särkee, etkä ole juuri edennyt. Ehkä hakemistosta olisi sittenkin apua kohdistamaan etsintää?",
                choices: [
                    { text: "Käytä HisKi-hakemistoa", target: "hiski_haku" }
                ]
            },
            hiski_haku: {
                text: "HisKi-haku syntymäajalla 12.5.1842 (ja muutaman päivän marginaalilla) antaa kaksi mahdollista osumaa Varsinais-Suomen alueella:<br><br>1. Lieto: Juho (s. 12.5.1842), isä torppari Matti Heikinpoika.<br>2. Paimio: Juho (s. 14.5.1842), isä talollinen Matti Juhonpoika.",
                choices: [
                    { text: "Tutki Paimion Juhoa alkuperäisistä kirkonkirjoista", target: "paimio_tutkinta" },
                    { text: "Tutki Liedon Juhoa alkuperäisistä kirkonkirjoista", target: "lieto_tutkinta" }
                ]
            },
            paimio_tutkinta: {
                text: "Etsit Paimion Juhon perheen rippikirjasta. Seuraat perheen vaiheita muutaman sivun eteenpäin, ja huomaat ikävän merkinnän: tämä Juho kuoli hinkuyskään 5-vuotiaana. Hän ei siis voi olla etsimäsi esi-isä.",
                choices: [
                    { text: "Palaa tutkimaan Liedon osumaa", target: "lieto_tutkinta" }
                ]
            },
            lieto_tutkinta: {
                text: "Löydät Liedon kastekirjasta torppari Matti Heikinpojan ja Maria Tuomaantyttären pojan Juhon, joka on syntynyt juuri 12.5.1842. Seuraavaksi sinun on varmistettava, onko tämä sama Juho, joka myöhemmin ilmaantui Turkuun.",
                clue: "Mahdolliset vanhemmat: Matti Heikinpoika ja Maria Tuomaantytär (Lieto).",
                choices: [
                    { text: "Etsi perhe Liedon rippikirjasta 1850-luvulta", target: "lieto_rk" },
                    { text: "Oleta tämä oikeaksi ja ala tutkia Matin ja Marian esivanhempia", target: "liian_nopeasti" }
                ]
            },
            liian_nopeasti: {
                text: "Innostut ja selvität Matin ja Marian sukuja 1700-luvulle asti. Myöhemmin kuitenkin selviää, ettet ollut yhdistänyt Liedon Juhoa aukottomasti Turun seppään. Mitä jos Liedon Juho muuttikin vaikka Amerikkaan? Arkistotutkimuksessa ei voi hyppiä sukupolvien yli.",
                choices: [
                    { text: "Palaa varmistamaan Juhon vaiheet rippikirjoista", target: "lieto_rk" }
                ]
            },
            lieto_rk: {
                text: "Löydät perheen Liedon rippikirjasta. Juho asuu kotonaan vuoteen 1860 asti. Sen jälkeen hänen nimensä kohdalla on merkintä ulosmuutosta ja viittaus muuttokirjaan numero 42.",
                choices: [
                    { text: "Tarkista Liedon ulosmuuttaneiden luettelo vuodelta 1860", target: "muuttaneet" }
                ]
            },
            muuttaneet: {
                text: "Etsit vuoden 1860 ulosmuuttaneiden luettelon. Numeron 42 kohdalla lukee: <i>'Renki Juho Matinpoika, muuttaa Turkuun sepän oppipojaksi.'</i><br><br>Tämä merkintä on puuttuva lenkki! Se sitoo kastekirjan Juhon ja Turun sepän toisiinsa aukottomasti. Olet onnistuneesti käyttänyt alkuperäislähteitä, soveltanut lähdekritiikkiä ja ratkaissut sukumysteerin!",
                clue: "Ratkaisu: Liedon ulosmuuttaneet 1860 vahvistaa muuton Turkuun sepän oppiin.",
                choices: [
                    { text: "Pelaa uudelleen", target: "start" }
                ]
            }
        };

        function updateInventoryList() {
            const listDiv = document.getElementById("inventory-list");
            if (inventory.length === 0) {
                listDiv.innerHTML = '<p class="empty-notebook">Ei vielä johtolankoja.</p>';
            } else {
                listDiv.innerHTML = inventory.map(item => `<div class="clue">${item}</div>`).join('');
            }
        }

        function renderNode(nodeId) {
            const node = storyNodes[nodeId];
            
            // Jos solmussa on uusi vihje ja sitä ei ole vielä kerätty
            if (node.clue && !inventory.includes(node.clue)) {
                inventory.push(node.clue);
                updateInventoryList();
            }

            // Nollaa peli jos palataan alkuun
            if (nodeId === 'start') {
                inventory = [];
                updateInventoryList();
            }

            // Päivitä teksti ja napit
            document.getElementById("story-text").innerHTML = node.text;
            
            const choicesDiv = document.getElementById("choices");
            choicesDiv.innerHTML = ''; // Tyhjennä vanhat napit
            
            node.choices.forEach(choice => {
                const button = document.createElement("button");
                button.innerHTML = choice.text;
                button.onclick = () => renderNode(choice.target);
                choicesDiv.appendChild(button);
            });
        }

        // Käynnistä peli
        renderNode('start');
    </script>
</body>
</html>
