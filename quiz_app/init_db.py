from app import app, db, Quiz, Question

print("Creating database...")

with app.app_context():
    db.drop_all()  # clear old data
    db.create_all()

    quizzes = []

    # ---- QUIZ 1: General Knowledge ----
    gk_quiz = Quiz(title="General Knowledge Quiz")
    gk_questions = [
    Question(quiz=gk_quiz, text="What is the capital of France?", option1="Berlin", option2="London", option3="Paris", option4="Rome", answer="Paris"),
    Question(quiz=gk_quiz, text="Which planet is called the Red Planet?", option1="Earth", option2="Mars", option3="Jupiter", option4="Saturn", answer="Mars"),
    Question(quiz=gk_quiz, text="Who wrote 'Romeo and Juliet'?", option1="Shakespeare", option2="Tolstoy", option3="Homer", option4="Milton", answer="Shakespeare"),
    Question(quiz=gk_quiz, text="What is the largest mammal?", option1="Elephant", option2="Blue Whale", option3="Shark", option4="Giraffe", answer="Blue Whale"),
    Question(quiz=gk_quiz, text="How many continents are there?", option1="5", option2="6", option3="7", option4="8", answer="7"),
    Question(quiz=gk_quiz, text="Which ocean is the largest?", option1="Indian", option2="Pacific", option3="Atlantic", option4="Arctic", answer="Pacific"),
    Question(quiz=gk_quiz, text="Who invented the telephone?", option1="Thomas Edison", option2="Alexander Graham Bell", option3="Nikola Tesla", option4="Albert Einstein", answer="Alexander Graham Bell"),
    Question(quiz=gk_quiz, text="Which country is known as the Land of the Rising Sun?", option1="China", option2="Japan", option3="Thailand", option4="India", answer="Japan"),
    Question(quiz=gk_quiz, text="What is the smallest prime number?", option1="0", option2="1", option3="2", option4="3", answer="2"),
    Question(quiz=gk_quiz, text="Which gas do humans need to breathe?", option1="Carbon Dioxide", option2="Oxygen", option3="Nitrogen", option4="Helium", answer="Oxygen"),
    Question(quiz=gk_quiz, text="How many sides does a hexagon have?", option1="5", option2="6", option3="7", option4="8", answer="6"),
    Question(quiz=gk_quiz, text="Which is the largest desert in the world?", option1="Sahara", option2="Gobi", option3="Kalahari", option4="Antarctica", answer="Antarctica"),
    Question(quiz=gk_quiz, text="Who painted the Mona Lisa?", option1="Leonardo da Vinci", option2="Michelangelo", option3="Pablo Picasso", option4="Vincent van Gogh", answer="Leonardo da Vinci"),
    Question(quiz=gk_quiz, text="Which language is the most spoken worldwide?", option1="English", option2="Hindi", option3="Mandarin Chinese", option4="Spanish", answer="Mandarin Chinese"),
    Question(quiz=gk_quiz, text="Which is the tallest mountain in the world?", option1="K2", option2="Mount Everest", option3="Kangchenjunga", option4="Lhotse", answer="Mount Everest"),
    Question(quiz=gk_quiz, text="How many players are there in a cricket team?", option1="9", option2="10", option3="11", option4="12", answer="11"),
    Question(quiz=gk_quiz, text="What is the currency of the USA?", option1="Euro", option2="Dollar", option3="Yen", option4="Pound", answer="Dollar"),
    Question(quiz=gk_quiz, text="Which organ purifies our blood?", option1="Heart", option2="Lungs", option3="Kidney", option4="Liver", answer="Kidney"),
    Question(quiz=gk_quiz, text="Who discovered gravity?", option1="Albert Einstein", option2="Galileo Galilei", option3="Isaac Newton", option4="Charles Darwin", answer="Isaac Newton"),
    Question(quiz=gk_quiz, text="Which festival is known as the festival of lights?", option1="Christmas", option2="Diwali", option3="Eid", option4="Holi", answer="Diwali"),
    Question(quiz=gk_quiz, text="Which metal is liquid at room temperature?", option1="Iron", option2="Mercury", option3="Gold", option4="Silver", answer="Mercury"),
    Question(quiz=gk_quiz, text="What is the national sport of Japan?", option1="Judo", option2="Sumo Wrestling", option3="Karate", option4="Baseball", answer="Sumo Wrestling"),
    Question(quiz=gk_quiz, text="Which country gifted the Statue of Liberty to the USA?", option1="UK", option2="France", option3="Germany", option4="Italy", answer="France"),
    Question(quiz=gk_quiz, text="How many bones are in the adult human body?", option1="206", option2="210", option3="201", option4="215", answer="206"),
    Question(quiz=gk_quiz, text="Which continent is the Sahara Desert located in?", option1="Asia", option2="Africa", option3="Australia", option4="South America", answer="Africa"),
    Question(quiz=gk_quiz, text="What is the boiling point of water?", option1="90°C", option2="100°C", option3="110°C", option4="120°C", answer="100°C"),
    Question(quiz=gk_quiz, text="Which bird is the fastest in the world?", option1="Eagle", option2="Peregrine Falcon", option3="Ostrich", option4="Hawk", answer="Peregrine Falcon"),
    Question(quiz=gk_quiz, text="Which blood type is known as the universal donor?", option1="A", option2="B", option3="O negative", option4="AB", answer="O negative"),
    Question(quiz=gk_quiz, text="What is the longest river in the world?", option1="Amazon", option2="Nile", option3="Ganga", option4="Mississippi", answer="Nile"),
    Question(quiz=gk_quiz, text="Which instrument measures earthquakes?", option1="Thermometer", option2="Barometer", option3="Seismograph", option4="Altimeter", answer="Seismograph"),
]

    
    quizzes.append((gk_quiz, gk_questions))

    # ---- QUIZ 2: Sports ----
    sports_quiz = Quiz(title="Sports Quiz")
    sports_questions = [
    Question(quiz=sports_quiz, text="How many players are on a soccer team on the field?", option1="9", option2="10", option3="11", option4="12", answer="11"),
    Question(quiz=sports_quiz, text="Which country has won the most FIFA World Cups?", option1="Germany", option2="Brazil", option3="Italy", option4="Argentina", answer="Brazil"),
    Question(quiz=sports_quiz, text="In which sport is the term 'love' used?", option1="Cricket", option2="Football", option3="Tennis", option4="Hockey", answer="Tennis"),
    Question(quiz=sports_quiz, text="Which sport is known as the 'gentleman's game'?", option1="Football", option2="Cricket", option3="Rugby", option4="Tennis", answer="Cricket"),
    Question(quiz=sports_quiz, text="How many rings are there on the Olympic flag?", option1="4", option2="5", option3="6", option4="7", answer="5"),
    Question(quiz=sports_quiz, text="What is the national sport of Canada?", option1="Ice Hockey", option2="Baseball", option3="Basketball", option4="Rugby", answer="Ice Hockey"),
    Question(quiz=sports_quiz, text="Which country won the first Cricket World Cup in 1975?", option1="Australia", option2="India", option3="West Indies", option4="England", answer="West Indies"),
    Question(quiz=sports_quiz, text="Who is known as the 'King of Football'?", option1="Cristiano Ronaldo", option2="Lionel Messi", option3="Diego Maradona", option4="Pele", answer="Pele"),
    Question(quiz=sports_quiz, text="In which country did the Olympics originate?", option1="Rome", option2="Egypt", option3="Greece", option4="France", answer="Greece"),
    Question(quiz=sports_quiz, text="Which sport uses the term 'checkmate'?", option1="Hockey", option2="Chess", option3="Boxing", option4="Tennis", answer="Chess"),
    Question(quiz=sports_quiz, text="What is the diameter of a basketball hoop in inches?", option1="18", option2="20", option3="22", option4="24", answer="18"),
    Question(quiz=sports_quiz, text="Who has won the most Grand Slam tennis titles (Men)?", option1="Roger Federer", option2="Rafael Nadal", option3="Novak Djokovic", option4="Pete Sampras", answer="Novak Djokovic"),
    Question(quiz=sports_quiz, text="Which country hosted the 2016 Summer Olympics?", option1="China", option2="Brazil", option3="Japan", option4="Russia", answer="Brazil"),
    Question(quiz=sports_quiz, text="What sport is Michael Jordan famous for?", option1="Baseball", option2="Basketball", option3="Tennis", option4="Football", answer="Basketball"),
    Question(quiz=sports_quiz, text="How long is a marathon race?", option1="41.195 km", option2="42.195 km", option3="43.195 km", option4="44.195 km", answer="42.195 km"),
    Question(quiz=sports_quiz, text="Which country is famous for sumo wrestling?", option1="China", option2="Japan", option3="Korea", option4="Thailand", answer="Japan"),
    Question(quiz=sports_quiz, text="What is the national sport of India?", option1="Hockey", option2="Cricket", option3="Kabaddi", option4="Football", answer="Hockey"),
    Question(quiz=sports_quiz, text="Who holds the record for the fastest 100m sprint?", option1="Usain Bolt", option2="Carl Lewis", option3="Tyson Gay", option4="Yohan Blake", answer="Usain Bolt"),
    Question(quiz=sports_quiz, text="In golf, what is the term for scoring one under par?", option1="Birdie", option2="Eagle", option3="Bogey", option4="Albatross", answer="Birdie"),
    Question(quiz=sports_quiz, text="Which country invented table tennis?", option1="China", option2="Japan", option3="England", option4="Germany", answer="England"),
    Question(quiz=sports_quiz, text="How many players are there in a volleyball team?", option1="5", option2="6", option3="7", option4="8", answer="6"),
    Question(quiz=sports_quiz, text="Which sport uses the term 'home run'?", option1="Football", option2="Baseball", option3="Cricket", option4="Rugby", answer="Baseball"),
    Question(quiz=sports_quiz, text="Who won the FIFA World Cup in 2018?", option1="Germany", option2="France", option3="Brazil", option4="Argentina", answer="France"),
    Question(quiz=sports_quiz, text="What color flag is waved in motor racing to indicate the winner?", option1="Red", option2="Black", option3="White", option4="Checkered", answer="Checkered"),
    Question(quiz=sports_quiz, text="Which sport uses a 'puck'?", option1="Hockey", option2="Ice Hockey", option3="Lacrosse", option4="Polo", answer="Ice Hockey"),
    Question(quiz=sports_quiz, text="How many sets are played in a standard volleyball match?", option1="3", option2="5", option3="7", option4="9", answer="5"),
    Question(quiz=sports_quiz, text="Which country is known for the haka dance before rugby matches?", option1="Australia", option2="South Africa", option3="New Zealand", option4="Fiji", answer="New Zealand"),
    Question(quiz=sports_quiz, text="Who is known as the 'God of Cricket'?", option1="Virat Kohli", option2="Ricky Ponting", option3="Sachin Tendulkar", option4="Brian Lara", answer="Sachin Tendulkar"),
    Question(quiz=sports_quiz, text="Which sport has positions called quarterback, linebacker, and wide receiver?", option1="Rugby", option2="American Football", option3="Baseball", option4="Cricket", answer="American Football"),
    Question(quiz=sports_quiz, text="In which sport do teams compete for the Stanley Cup?", option1="Basketball", option2="Ice Hockey", option3="Baseball", option4="Rugby", answer="Ice Hockey"),
]

    quizzes.append((sports_quiz, sports_questions))

    # ---- QUIZ 3: Movies ----
    movies_quiz = Quiz(title="Movies Quiz")
    movies_questions = [
    Question(quiz=movies_quiz, text="Which movie won the first Academy Award for Best Picture?", option1="Wings", option2="Gone with the Wind", option3="Casablanca", option4="The Jazz Singer", answer="Wings"),
    Question(quiz=movies_quiz, text="Who directed the movie Titanic?", option1="James Cameron", option2="Steven Spielberg", option3="Christopher Nolan", option4="Martin Scorsese", answer="James Cameron"),
    Question(quiz=movies_quiz, text="In The Matrix, does Neo take the blue pill or the red pill?", option1="Blue Pill", option2="Red Pill", option3="Both", option4="None", answer="Red Pill"),
    Question(quiz=movies_quiz, text="Who played Jack Dawson in Titanic?", option1="Brad Pitt", option2="Leonardo DiCaprio", option3="Tom Cruise", option4="Matt Damon", answer="Leonardo DiCaprio"),
    Question(quiz=movies_quiz, text="Which animated movie features a talking snowman named Olaf?", option1="Shrek", option2="Frozen", option3="Tangled", option4="Moana", answer="Frozen"),
    Question(quiz=movies_quiz, text="What is the highest-grossing movie of all time (as of 2025)?", option1="Avatar", option2="Avengers: Endgame", option3="Titanic", option4="Star Wars: The Force Awakens", answer="Avatar"),
    Question(quiz=movies_quiz, text="Who directed Inception?", option1="Christopher Nolan", option2="Quentin Tarantino", option3="James Cameron", option4="Ridley Scott", answer="Christopher Nolan"),
    Question(quiz=movies_quiz, text="Which movie is known for the quote 'Say hello to my little friend'?", option1="Scarface", option2="The Godfather", option3="Goodfellas", option4="Casino", answer="Scarface"),
    Question(quiz=movies_quiz, text="In which year was the first Harry Potter movie released?", option1="1999", option2="2000", option3="2001", option4="2002", answer="2001"),
    Question(quiz=movies_quiz, text="Which actor played the Joker in The Dark Knight?", option1="Heath Ledger", option2="Joaquin Phoenix", option3="Jack Nicholson", option4="Jared Leto", answer="Heath Ledger"),
    Question(quiz=movies_quiz, text="Which movie features the song 'My Heart Will Go On'?", option1="The Bodyguard", option2="Titanic", option3="Moulin Rouge", option4="Pretty Woman", answer="Titanic"),
    Question(quiz=movies_quiz, text="Who directed Jurassic Park?", option1="James Cameron", option2="Steven Spielberg", option3="George Lucas", option4="Michael Bay", answer="Steven Spielberg"),
    Question(quiz=movies_quiz, text="Which movie won the Oscar for Best Picture in 2020?", option1="1917", option2="Parasite", option3="Joker", option4="Ford v Ferrari", answer="Parasite"),
    Question(quiz=movies_quiz, text="What is the name of Iron Man’s AI assistant?", option1="Jarvis", option2="Friday", option3="Karen", option4="Ultron", answer="Jarvis"),
    Question(quiz=movies_quiz, text="Which movie franchise features Jack Sparrow?", option1="Harry Potter", option2="Pirates of the Caribbean", option3="Lord of the Rings", option4="Star Wars", answer="Pirates of the Caribbean"),
    Question(quiz=movies_quiz, text="Who played Forrest Gump?", option1="Tom Hanks", option2="Matt Damon", option3="Robin Williams", option4="Brad Pitt", answer="Tom Hanks"),
    Question(quiz=movies_quiz, text="Which movie is set in the fictional African nation of Wakanda?", option1="The Lion King", option2="Coming to America", option3="Black Panther", option4="Avatar", answer="Black Panther"),
    Question(quiz=movies_quiz, text="Who played the role of Harry Potter?", option1="Elijah Wood", option2="Daniel Radcliffe", option3="Rupert Grint", option4="Tom Holland", answer="Daniel Radcliffe"),
    Question(quiz=movies_quiz, text="Which film features the line 'I am your father'?", option1="The Empire Strikes Back", option2="Return of the Jedi", option3="A New Hope", option4="Revenge of the Sith", answer="The Empire Strikes Back"),
    Question(quiz=movies_quiz, text="Who is the main character in The Lion King?", option1="Mufasa", option2="Scar", option3="Simba", option4="Timon", answer="Simba"),
    Question(quiz=movies_quiz, text="Which movie had a character called Tony Montana?", option1="Scarface", option2="Goodfellas", option3="The Godfather", option4="Casino", answer="Scarface"),
    Question(quiz=movies_quiz, text="In Avengers: Endgame, who sacrifices themselves to get the Soul Stone?", option1="Iron Man", option2="Black Widow", option3="Captain America", option4="Hawkeye", answer="Black Widow"),
    Question(quiz=movies_quiz, text="Who directed The Godfather?", option1="Martin Scorsese", option2="Francis Ford Coppola", option3="Steven Spielberg", option4="Stanley Kubrick", answer="Francis Ford Coppola"),
    Question(quiz=movies_quiz, text="Which movie features a character named Andy Dufresne?", option1="The Green Mile", option2="Shawshank Redemption", option3="American History X", option4="Se7en", answer="Shawshank Redemption"),
    Question(quiz=movies_quiz, text="Which animated movie is about toys that come to life?", option1="Toy Story", option2="Cars", option3="Finding Nemo", option4="Frozen", answer="Toy Story"),
    Question(quiz=movies_quiz, text="Which movie won the Oscar for Best Picture in 1994?", option1="Pulp Fiction", option2="The Shawshank Redemption", option3="Forrest Gump", option4="Braveheart", answer="Forrest Gump"),
    Question(quiz=movies_quiz, text="Which movie has the quote 'I’ll be back'?", option1="Predator", option2="The Terminator", option3="Commando", option4="Total Recall", answer="The Terminator"),
    Question(quiz=movies_quiz, text="Who directed Interstellar?", option1="Ridley Scott", option2="James Cameron", option3="Christopher Nolan", option4="Stanley Kubrick", answer="Christopher Nolan"),
    Question(quiz=movies_quiz, text="Which Pixar movie is about emotions inside a girl’s head?", option1="Soul", option2="Inside Out", option3="Up", option4="Coco", answer="Inside Out"),
    Question(quiz=movies_quiz, text="Which movie features a shark terrorizing a beach town?", option1="Jaws", option2="The Meg", option3="Sharknado", option4="Deep Blue Sea", answer="Jaws"),
]

    quizzes.append((movies_quiz, movies_questions))

    # ---- QUIZ 4: History ----
    history_quiz = Quiz(title="History Quiz")
    history_questions = [
    Question(quiz=history_quiz, text="Who was the first President of the United States?", option1="Thomas Jefferson", option2="Abraham Lincoln", option3="George Washington", option4="John Adams", answer="George Washington"),
    Question(quiz=history_quiz, text="In which year did World War II end?", option1="1943", option2="1944", option3="1945", option4="1946", answer="1945"),
    Question(quiz=history_quiz, text="Who was the first man to step on the moon?", option1="Buzz Aldrin", option2="Yuri Gagarin", option3="Neil Armstrong", option4="Michael Collins", answer="Neil Armstrong"),
    Question(quiz=history_quiz, text="Which ancient civilization built the pyramids?", option1="Romans", option2="Greeks", option3="Egyptians", option4="Mesopotamians", answer="Egyptians"),
    Question(quiz=history_quiz, text="Who discovered America in 1492?", option1="Vasco da Gama", option2="Christopher Columbus", option3="Ferdinand Magellan", option4="Marco Polo", answer="Christopher Columbus"),
    Question(quiz=history_quiz, text="Who was the first Prime Minister of India?", option1="Mahatma Gandhi", option2="Jawaharlal Nehru", option3="Sardar Patel", option4="Indira Gandhi", answer="Jawaharlal Nehru"),
    Question(quiz=history_quiz, text="The Great Wall of China was built to protect against which group?", option1="Romans", option2="Mongols", option3="Japanese", option4="Persians", answer="Mongols"),
    Question(quiz=history_quiz, text="Who was known as the Iron Lady?", option1="Indira Gandhi", option2="Margaret Thatcher", option3="Angela Merkel", option4="Queen Elizabeth I", answer="Margaret Thatcher"),
    Question(quiz=history_quiz, text="Who was the first emperor of China?", option1="Mao Zedong", option2="Qin Shi Huang", option3="Sun Yat-sen", option4="Kublai Khan", answer="Qin Shi Huang"),
    Question(quiz=history_quiz, text="Which empire was ruled by Genghis Khan?", option1="Ottoman Empire", option2="Mongol Empire", option3="Roman Empire", option4="Persian Empire", answer="Mongol Empire"),
    Question(quiz=history_quiz, text="Who was the first woman to fly solo across the Atlantic Ocean?", option1="Valentina Tereshkova", option2="Amelia Earhart", option3="Sally Ride", option4="Kalpana Chawla", answer="Amelia Earhart"),
    Question(quiz=history_quiz, text="Who invented the light bulb?", option1="Thomas Edison", option2="Alexander Graham Bell", option3="Nikola Tesla", option4="James Watt", answer="Thomas Edison"),
    Question(quiz=history_quiz, text="Which war was fought between the North and South regions of the United States?", option1="World War I", option2="American Revolution", option3="American Civil War", option4="Vietnam War", answer="American Civil War"),
    Question(quiz=history_quiz, text="Who was the leader of Germany during World War II?", option1="Adolf Hitler", option2="Joseph Stalin", option3="Benito Mussolini", option4="Winston Churchill", answer="Adolf Hitler"),
    Question(quiz=history_quiz, text="In which year did India gain independence?", option1="1945", option2="1946", option3="1947", option4="1948", answer="1947"),
    Question(quiz=history_quiz, text="Who was the first man to orbit the Earth?", option1="Neil Armstrong", option2="Yuri Gagarin", option3="John Glenn", option4="Valentina Tereshkova", answer="Yuri Gagarin"),
    Question(quiz=history_quiz, text="The Cold War was mainly between which two countries?", option1="USA and China", option2="USA and USSR", option3="USA and Germany", option4="USA and Japan", answer="USA and USSR"),
    Question(quiz=history_quiz, text="Who painted the Mona Lisa?", option1="Pablo Picasso", option2="Leonardo da Vinci", option3="Michelangelo", option4="Raphael", answer="Leonardo da Vinci"),
    Question(quiz=history_quiz, text="Who was the first female Prime Minister of India?", option1="Pratibha Patil", option2="Sonia Gandhi", option3="Indira Gandhi", option4="Sarojini Naidu", answer="Indira Gandhi"),
    Question(quiz=history_quiz, text="Which empire built the Colosseum?", option1="Roman Empire", option2="Greek Empire", option3="Ottoman Empire", option4="Byzantine Empire", answer="Roman Empire"),
    Question(quiz=history_quiz, text="Who was the first emperor of Rome?", option1="Julius Caesar", option2="Augustus", option3="Nero", option4="Constantine", answer="Augustus"),
    Question(quiz=history_quiz, text="Which year did World War I begin?", option1="1912", option2="1913", option3="1914", option4="1915", answer="1914"),
    Question(quiz=history_quiz, text="Who was the British Prime Minister during World War II?", option1="Neville Chamberlain", option2="Winston Churchill", option3="Clement Attlee", option4="Harold Macmillan", answer="Winston Churchill"),
    Question(quiz=history_quiz, text="Who was known as the Father of the Nation in India?", option1="Subhas Chandra Bose", option2="Mahatma Gandhi", option3="Bhagat Singh", option4="Jawaharlal Nehru", answer="Mahatma Gandhi"),
    Question(quiz=history_quiz, text="Which famous wall fell in 1989?", option1="China Wall", option2="Berlin Wall", option3="Hadrian’s Wall", option4="Iron Curtain", answer="Berlin Wall"),
    Question(quiz=history_quiz, text="Who discovered penicillin?", option1="Alexander Fleming", option2="Marie Curie", option3="Louis Pasteur", option4="Edward Jenner", answer="Alexander Fleming"),
    Question(quiz=history_quiz, text="Who was the first president of South Africa after apartheid?", option1="Jacob Zuma", option2="Nelson Mandela", option3="Thabo Mbeki", option4="Desmond Tutu", answer="Nelson Mandela"),
    Question(quiz=history_quiz, text="Which civilization developed cuneiform writing?", option1="Egyptians", option2="Sumerians", option3="Romans", option4="Chinese", answer="Sumerians"),
    Question(quiz=history_quiz, text="Who led the Indian Rebellion of 1857?", option1="Tipu Sultan", option2="Rani Lakshmibai", option3="Mangal Pandey", option4="Shivaji", answer="Mangal Pandey"),
    Question(quiz=history_quiz, text="Which empire was ruled by Cleopatra?", option1="Greek", option2="Roman", option3="Egyptian", option4="Persian", answer="Egyptian"),
]

    quizzes.append((history_quiz, history_questions))

    # ---- QUIZ 5: Science ----
    science_quiz = Quiz(title="Science Quiz")
    science_questions = [
    Question(quiz=science_quiz, text="What is the chemical symbol for water?", option1="O2", option2="H2O", option3="CO2", option4="NaCl", answer="H2O"),
    Question(quiz=science_quiz, text="What planet is known as the Red Planet?", option1="Venus", option2="Mars", option3="Jupiter", option4="Mercury", answer="Mars"),
    Question(quiz=science_quiz, text="What gas do humans need to survive?", option1="Carbon dioxide", option2="Oxygen", option3="Nitrogen", option4="Hydrogen", answer="Oxygen"),
    Question(quiz=science_quiz, text="What part of the cell contains genetic material?", option1="Cytoplasm", option2="Nucleus", option3="Ribosome", option4="Mitochondria", answer="Nucleus"),
    Question(quiz=science_quiz, text="Which element has the chemical symbol 'O'?", option1="Osmium", option2="Oxygen", option3="Ozone", option4="Oganesson", answer="Oxygen"),
    Question(quiz=science_quiz, text="What force keeps us on the ground?", option1="Magnetism", option2="Gravity", option3="Friction", option4="Inertia", answer="Gravity"),
    Question(quiz=science_quiz, text="Which blood cells fight infection?", option1="Red blood cells", option2="White blood cells", option3="Platelets", option4="Plasma", answer="White blood cells"),
    Question(quiz=science_quiz, text="What is the boiling point of water at sea level?", option1="90°C", option2="100°C", option3="120°C", option4="80°C", answer="100°C"),
    Question(quiz=science_quiz, text="Which planet is the largest in our solar system?", option1="Saturn", option2="Jupiter", option3="Neptune", option4="Earth", answer="Jupiter"),
    Question(quiz=science_quiz, text="Which gas do plants absorb during photosynthesis?", option1="Oxygen", option2="Carbon dioxide", option3="Nitrogen", option4="Hydrogen", answer="Carbon dioxide"),
    Question(quiz=science_quiz, text="What is the hardest natural substance on Earth?", option1="Gold", option2="Diamond", option3="Steel", option4="Quartz", answer="Diamond"),
    Question(quiz=science_quiz, text="Which organ pumps blood through the body?", option1="Liver", option2="Brain", option3="Heart", option4="Lungs", answer="Heart"),
    Question(quiz=science_quiz, text="Which vitamin is produced when skin is exposed to sunlight?", option1="Vitamin A", option2="Vitamin B12", option3="Vitamin C", option4="Vitamin D", answer="Vitamin D"),
    Question(quiz=science_quiz, text="What is the center of an atom called?", option1="Proton", option2="Electron", option3="Nucleus", option4="Neutron", answer="Nucleus"),
    Question(quiz=science_quiz, text="Which organ in the body controls thoughts and memory?", option1="Heart", option2="Liver", option3="Brain", option4="Kidney", answer="Brain"),
    Question(quiz=science_quiz, text="Which gas makes up most of Earth’s atmosphere?", option1="Oxygen", option2="Nitrogen", option3="Carbon dioxide", option4="Argon", answer="Nitrogen"),
    Question(quiz=science_quiz, text="What type of star is the Sun?", option1="Red giant", option2="White dwarf", option3="Yellow dwarf", option4="Neutron star", answer="Yellow dwarf"),
    Question(quiz=science_quiz, text="Which bone protects the brain?", option1="Ribcage", option2="Skull", option3="Spine", option4="Pelvis", answer="Skull"),
    Question(quiz=science_quiz, text="What is the study of living organisms called?", option1="Chemistry", option2="Biology", option3="Physics", option4="Geology", answer="Biology"),
    Question(quiz=science_quiz, text="Which is the smallest unit of life?", option1="Tissue", option2="Cell", option3="Organ", option4="Molecule", answer="Cell"),
    Question(quiz=science_quiz, text="What planet is closest to the Sun?", option1="Venus", option2="Mercury", option3="Mars", option4="Earth", answer="Mercury"),
    Question(quiz=science_quiz, text="What is the speed of light?", option1="300,000 km/s", option2="150,000 km/s", option3="1,000 km/s", option4="30,000 km/s", answer="300,000 km/s"),
    Question(quiz=science_quiz, text="Which organ helps in breathing?", option1="Kidneys", option2="Lungs", option3="Liver", option4="Heart", answer="Lungs"),
    Question(quiz=science_quiz, text="Which planet has a famous ring system?", option1="Jupiter", option2="Saturn", option3="Uranus", option4="Neptune", answer="Saturn"),
    Question(quiz=science_quiz, text="What part of the plant conducts photosynthesis?", option1="Roots", option2="Stem", option3="Leaves", option4="Flowers", answer="Leaves"),
    Question(quiz=science_quiz, text="Which metal is liquid at room temperature?", option1="Iron", option2="Mercury", option3="Aluminium", option4="Copper", answer="Mercury"),
    Question(quiz=science_quiz, text="What type of blood do universal donors have?", option1="A", option2="B", option3="AB", option4="O negative", answer="O negative"),
    Question(quiz=science_quiz, text="Which scientist proposed the theory of relativity?", option1="Isaac Newton", option2="Albert Einstein", option3="Galileo Galilei", option4="Nikola Tesla", answer="Albert Einstein"),
    Question(quiz=science_quiz, text="What part of the body filters blood?", option1="Heart", option2="Kidneys", option3="Lungs", option4="Stomach", answer="Kidneys"),
    Question(quiz=science_quiz, text="Which particle carries a negative charge?", option1="Proton", option2="Electron", option3="Neutron", option4="Photon", answer="Electron"),
]

    quizzes.append((science_quiz, science_questions))

    # ---- SAVE ALL ----
    for quiz, questions in quizzes:
        db.session.add(quiz)
        db.session.add_all(questions)

    db.session.commit()
    print("✅ Quizzes with 30 questions each created successfully!")
