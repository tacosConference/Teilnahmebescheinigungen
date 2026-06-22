# Teilnahmebescheinigungen

Automatically generates certifications of participation (= participation certifications = certificates of attendance = “Teilnahmebescheinigungen”) for 35th TaCoS 2026.

Should be adjustable to generate certifications for future TaCoS as well.

### Generating Participation Certifications

Create a file (e.g. named `generation_requests.csv`) containing requests to generate participation certifications with all necessary details, e.g. like this:

```csv
fullName,contributionType,contributionTitle
Luca Mustermensch,,
Robby Robobert,,
```

You can put arbitrarily many requests in this file.

Then, start the application:

```bash
cat ./instance/generation_requests.csv | uv run -m teilnahmebescheinigungen ./instance/generated-pdfs
```

The generated PDFs will be placed into the `./instance/generated-pdfs` folder. Of course, you can also specify any other path.

## Credits

Parts of the code are stolen from https://gitlab.com/schwalbe-hd/pdf-generator by the same author.
