# Vérificateur de mots de passe
Ce programme évalue la robustesse d'un mot de passe : il calcule son entropie, vérifie s'il est courant ou présent dans des fuites connues, puis propose des conseils pour l'améliorer.

## Fonctionnalités
- calcule l'entropie du mot de passe en bits
- masque la saisie du mot de passe avec des étoiles
- évalue le niveau de sécurité du mot de passe 
- fournit des conseils à l'utilisateur pour améliorer son mot de passe
- détecte les mots de passe courants et leurs variantes simples
- vérifie si le mot de passe figure dans des fuites connues (Have I Been Pwned)
- dispose de tests pytest, exécutables sans connexion internet

## Installations

- git clone https://github.com/Steeve-B78/verificateur-mdp.git
- cd verificateur-mdp
- python -m pip install pwinput pytest requests flask

## Utilisation
- Lancez le programme avec la commande : python verificateur.py
- Saisissez ensuite votre mot de passe lorsque le programme vous le demande

![Capture d'écran](capture.png)


Voici un aperçu de ce qu'affiche le code 


## Comment ça marche

L'entropie du mot de passe est calculée en bits.

- En dessous de 40 bits : le mot de passe est considéré comme faible
- Entre 40 et 60 bits : le mot de passe est considéré comme moyen
- Au dessus de 60 bits : le mot de passe est considéré comme fort

Le programme fournit également des conseils pour aider l'utilisateur à améliorer son mot de passe
Un mot de passe courant ou présent dans une fuite est classé « Faible ».

Pour la vérification des fuites, le mot de passe n'est jamais envoyé : seuls les 5 premiers caractères de son empreinte SHA-1 sont transmis à l'API, et la comparaison se fait sur votre ordinateur. Sans connexion, le programme reste utilisable, mais cette vérification n'est pas faite.

## Ce que j'ai appris

Durant la conception de ce programme j'ai appris plusieurs notions, notamment le calcule de l'entropie d'un mot de passe, la sauvegarde de mon travail sur GitHub avec Git dans le terminal et la réalisation de tests pour vérifier le bon fonctionnement du programme. j'ai également découvert comment organiser un projet Python et rédiger sa documentation. J'ai aussi appris à calculer une empreinte avec hashlib, à interroger une API avec requests, à gérer les erreurs réseau et à simuler des réponses avec monkeypatch.


## Interface

Une interface web avec Flask est en cours de développement.