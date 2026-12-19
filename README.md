# Smart Environment

## Projet de fin de module Cloud Computing et Internet des Objets (IoT) – S5

### 1. Présentation

Smart Environment est un système de surveillance et de régulation environnementale basé sur trois salles simulées.

Le système permet de :

- Mesurer la température, l'humidité et le CO2.
- Surveiller l'état de chaque salle.
- Détecter les niveaux normal, attention et critique.
- Commander automatiquement les ventilateurs.
- Consulter les mesures et les alertes sur un tableau de bord.
- Enregistrer et consulter l'historique dans MySQL.

### 2. Technologies utilisées

- Python
- MQTT avec Eclipse Mosquitto
- Node-RED et Node-RED Dashboard 2
- MySQL 8
- Docker et Docker Compose

### 3. Prérequis

- Docker Desktop installé et démarré.
- Git installé.
- Un navigateur Web.

### 4. Télécharger le projet

```powershell
git clone https://github.com/wafaeallame-cyber/Smart_Environment.git
cd Smart_Environment
```

### 5. Démarrage des services

Aucune configuration manuelle n'est nécessaire : les mots de passe de démonstration sont déjà intégrés au projet.

```powershell
docker compose up --build -d
docker compose ps
```

### 6. Restauration de la base de données

Attendre environ 30 secondes que MySQL démarre, puis importer la sauvegarde :

```powershell
Get-Content .\mysql_backup.sql -Raw | docker exec -i smart_mysql sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD"'
```

Un avertissement « Using a password on the command line interface can be insecure » est normal.

Le fichier `mysql_backup.sql` contient la base `smart_env`, ses quatre tables et les données sauvegardées.

### 7. Node-RED

Ouvrir http://localhost:1880

Les flux, les nœuds (MySQL, Dashboard 2) et les identifiants MQTT / MySQL sont préconfigurés. Il n'y a rien à saisir.

### 8. Tableau de bord

Ouvrir http://localhost:1880/dashboard

Le tableau de bord permet de consulter les mesures, les états des salles, les ventilateurs, les alertes et les statistiques.

### 9. Arrêt du projet

```powershell
docker compose down
```

Pour supprimer aussi les données persistantes de MySQL :

```powershell
docker compose down -v
```

Attention : cette deuxième commande supprime les données stockées dans le volume MySQL.

### 10. Mots de passe

Les mots de passe par défaut (`smart1234` pour MQTT, `root1234` pour MySQL) sont réservés à ce projet de démonstration.

### 11. Rapport du projet

Le rapport détaillé est disponible dans :

`Rapport_Smart_Environment.pdf`