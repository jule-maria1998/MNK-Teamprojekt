M-N-K Game

Über das Projekt

Im Rahmen dieses Projekts haben wir ein M-N-K-Spiel mit Python entwickelt. Das Spiel basiert auf dem bekannten Tic-Tac-Toe-Prinzip, lässt sich aber in seiner Größe und Gewinnbedingung frei anpassen.

Zu Beginn können die Spieler selbst festlegen, wie viele Zeilen und Spalten das Spielfeld haben soll und wie viele eigene Symbole in einer Reihe benötigt werden, um zu gewinnen.

Neben menschlichen Spielern können auch zwei verschiedene Computergegner ausgewählt werden. Dadurch ist es möglich, sowohl gegeneinander als auch gegen den Computer zu spielen.


Spielprinzip

Zwei Spieler setzen abwechselnd ihre Symbole auf das Spielfeld. Spieler 1 verwendet ein X, Spieler 2 ein O.

Gewonnen hat derjenige, der zuerst die festgelegte Anzahl an eigenen Symbolen in einer zusammenhängenden Reihe erreicht. Dabei werden horizontale, vertikale und beide diagonalen Richtungen berücksichtigt.

Sind keine freien Felder mehr vorhanden und konnte keiner der Spieler die Gewinnbedingung erfüllen, endet das Spiel unentschieden.


Spielertypen

Beim Start des Spiels kann für jeden der beiden Spieler ein Spielertyp ausgewählt werden.

HumanPlayer: Ein menschlicher Spieler gibt seinen gewünschten Zug über die Konsole ein. Die Eingabe erfolgt über die Spaltenbuchstaben und Zeilennummern. Ungültige Eingaben und bereits belegte Felder werden abgefangen.

RandomPlayer: Dieser Computergegner wählt zufällig ein noch freies Feld aus.

SmartPlayer: Dieser Computergegner berücksichtigt die aktuelle Spielsituation. Er versucht zunächst, selbst einen direkten Gewinn zu erzielen. Ist das nicht möglich, versucht er einen unmittelbar bevorstehenden Gewinn des Gegners zu verhindern. Gibt es keine solche Möglichkeit, wählt er ein für ihn günstiges freies Feld.

Technische Umsetzung

Das Programm wurde objektorientiert aufgebaut. Die einzelnen Aufgaben sind auf verschiedene Klassen verteilt.


Board

Die Klasse Board ist für die Verwaltung des Spielfelds zuständig. Das Spielfeld wird als zweidimensionales NumPy-Array dargestellt.

Sie übernimmt unter anderem:

Das Setzen der Spielersymbole.

Die Darstellung des Spielfelds in der Konsole.

Die Überprüfung, ob noch freie Felder vorhanden sind.

Die Erkennung einer Gewinnkombination.

Für die Gewinnüberprüfung werden verschiedene Masken verwendet, mit denen horizontale, vertikale und diagonale Spielfeldbereiche untersucht werden.


Game

Die Klasse Game übernimmt die Steuerung des eigentlichen Spiels.

Sie verwaltet die beiden Spieler, erstellt das Spielfeld und führt die Spielrunde aus. Dabei wechseln sich die Spieler mit ihren Zügen ab. Nach jedem Zug wird überprüft, ob ein Spieler gewonnen hat oder das Spiel unentschieden endet.

Player

Die Klasse Player bildet die Grundlage für die verschiedenen Spielertypen.

Sie enthält gemeinsame Eigenschaften und Methoden, beispielsweise den Namen, die Spielernummer und die Umwandlung zwischen der Koordinatendarstellung und der Eingabe über Spaltenbuchstaben und Zeilennummern.

Die Klassen HumanPlayer, RandomPlayer und SmartPlayer bauen auf dieser Basisklasse auf und implementieren jeweils ihre eigene Art der Zugauswahl.

Vorausgesetzte Installationen

Python 3.14, NumPy