# Design

Ce fichier reprend tout le design de la plateforme, de l'ingestion jusqu'à l'analyse.

### Jeu de données

Le jeu de données `Home Credit Default Risk` libre accès sur kaggle répertorie les prêts octroiés ou pas par l'entreprise
`Home Credit` pour les personnes faiblement bancarisées.
Ces types de jeu de données constituent une alternative pour le `scoring credit` pour les pays ayant un faible taux de bancarisation et permettre un accès au crédit malgré tout.

Il contient 7 tables :

1. `application_{train|test}`: C'est la table principale qui contient les infos de chaque prêt, au moment de l'octroi ou rejet.
2. `bureau`: Informations sur d'autres prêts auprès d'autres institutions financières.
3. `bureau_balance`: balance mensuelle de chaque précédent prêt
4. `POS_CASH_balance`: états mensuels des précédents prêts, en point de vente ou en cash
5. `credit_card_balance`: états mensuels des précédents prêts de carte de crédit
6. `previous_application`: toutes les précédentes demandes de prêt
7. `installments_payments`: historique de chaque paiement ou non par tranche de chaque credit


`HomeCredit_columns_description`: (N'est pas une table en soi) description de chaque colonne pour chacune des tables

### Schemas table

![](../images/tables.png)

### KPI (KEY PERFORMANCE INDICATOR)

1. **Encours par mois** : somme des montants de crédit encore actifs ce mois-là
2. **Production mensuelle** : somme des montants de crédit octroié ce mois-là
3. **Taux d'impayés DPD 30** : nombre d'échéances payées avec 30 jours de retard ÷ nombre d'échéances dûes, par mois.
4. **Taux de recouvrement** : montant réellement payés ÷ montant qui est dû, par mois.
5. **Montant moyen de credit** : par type de crédit
6. **Top 10 segments clients par encours** : Tranche de revenu du client, créee en semaine 3.

### Tables finales

![](../images/star_schema.png)
