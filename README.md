\# Smart Environment



\## Projet de fin de module Cloud Computing et Internet des Objets (IoT) – S5



\### 1. Présentation



Smart Environment est un système de surveillance et de régulation environnementale basé sur trois salles simulées.



Le système permet de :



\- Mesurer la température, l'humidité et le CO2.

\- Surveiller l'état de chaque salle.

\- Détecter les niveaux normal, attention et critique.

\- Commander automatiquement les ventilateurs.

\- Consulter les mesures et les alertes sur un tableau de bord.

\- Enregistrer et consulter l'historique dans MySQL.



\### 2. Technologies utilisées



\- Python

\- MQTT avec Eclipse Mosquitto

\- Node-RED

\- Node-RED Dashboard 2

\- MySQL 8

\- Docker et Docker Compose



\### 3. Prérequis



\- Docker Desktop installé et démarré.

\- Git installé.

\- Un navigateur Web.



\### 4. Télécharger le projet



Cloner le dépôt :



```powershell

git clone https://github.com/wafaeallame-cyber/Smart\_Environment.git

cd Smart\_Environment

```



\### 5. Configuration des mots de passe



Créer le fichier `.env` :



```powershell

Copy-Item .env.example .env

notepad .env

```



Remplacer les valeurs d'exemple par des mots de passe personnels :



```env

MQTT\_PASSWORD=VotreMotDePasseMQTT

MYSQL\_ROOT\_PASSWORD=VotreMotDePasseMySQL

```



Enregistrer le fichier.



Créer le fichier de mot de passe Mosquitto pour l'utilisateur `smartuser` :



```powershell

docker run --rm -it --entrypoint mosquitto\_passwd -v "${PWD}/mosquitto:/mosquitto/config" eclipse-mosquitto:2 -c /mosquitto/config/password.txt smartuser

```



Utiliser le même mot de passe MQTT que celui défini dans `.env`.



\### 6. Démarrage des services



Lancer les conteneurs :



```powershell

docker compose up --build -d

```



Vérifier leur état :



```powershell

docker compose ps

```



\### 7. Restauration de la base de données



Après le démarrage de MySQL, importer la sauvegarde :



```powershell

Get-Content .\\mysql\_backup.sql -Raw | docker exec -i smart\_mysql sh -c 'mysql -uroot -p"$MYSQL\_ROOT\_PASSWORD"'

```



Le fichier `mysql\_backup.sql` contient la base `smart\_env`, ses quatre tables et les données sauvegardées.



\### 8. Configuration de Node-RED



Ouvrir l'éditeur :



http://localhost:1880



Le fichier `dashboard/flows.json` contient les flux du projet.



Vérifier les paramètres de connexion :



\*\*MQTT\*\*



\- Broker : `mosquitto`

\- Port : `1883`

\- Username : `smartuser`

\- Password : le mot de passe défini dans `.env`



\*\*MySQL\*\*



\- Host : `mysql`

\- Port : `3306`

\- Database : `smart\_env`

\- Username : `root`

\- Password : le mot de passe défini dans `.env`



Enregistrer les identifiants dans Node-RED, puis cliquer sur Deploy.



Les dépendances Node-RED sont déclarées dans `dashboard/package.json`.



\### 9. Accès au tableau de bord



Ouvrir :



http://localhost:1880/dashboard



Le tableau de bord permet de consulter les mesures, les états des salles, les ventilateurs, les alertes et les statistiques.



\### 10. Arrêt du projet



Pour arrêter les conteneurs :



```powershell

docker compose down

```



Pour arrêter les conteneurs et supprimer également les données persistantes de MySQL :



```powershell

docker compose down -v

```



Attention : cette deuxième commande supprime les données stockées dans le volume MySQL.



\### 11. Rapport du projet



Le rapport détaillé est disponible dans :



`Rapport\_Smart\_Environment.pdf`

