# Data Instructions

The full SECOP II dataset is too large to store in this repository.

To download a reproducible analytical sample from Datos Abiertos Colombia, run:

```bash
python main.py download
```

By default, the command downloads 50,000 records ordered by the most recent signature date and stores them as:

```text
data/secop_contracts_sample.csv
```

You can change the number of records:

```bash
python main.py download --limit 80000
```

Source page:

https://www.datos.gov.co/Estad-sticas-Nacionales/SECOP-II-Contratos-Electr-nicos/jbjy-vk9h
