# Data provenance

| Resource | Use in this project | Provenance to retain |
|---|---|---|
| Open Targets Platform | Target annotations and disease-associated target scores | API endpoint, query identifier, disease ID, retrieval time, datasource scores, platform release where known |
| ChEMBL | Target metadata and assay activity records | ChEMBL target ID, activity ID, assay ID, standard type/value/units, source URL, retrieval time |
| Synthetic demo fixture | UI and test flow only | Explicit `BioTarget synthetic fixture` source marker and `example.invalid` URL |

Do not treat missing data as negative evidence. Do not combine assay values with different endpoints or units without a justified normalisation protocol. Review upstream data terms before redistributing derived datasets.
