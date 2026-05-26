# Docs-as-Code Pipeline

This repository contains an automated Docs-as-Code pipeline that converts legacy Word documents (.docx) into a static HTML developer portal using AsciiDoc, PlantUML, and Maven.

## Pipeline Overview

1. Ingestion: Convert legacy .docx files using Pandoc.
2. Refinement: Engineers enhance the raw .adoc with PlantUML and code blocks.
3. Automation: Maven and the Asciidoctor plugin compile the documentation, render diagrams, and inject JavaScript.
4. Deployment: A static HTML/CSS/JS site is generated for hosting.

## Project Structure

* `convert.bat`: Windows batch script to convert .docx to .adoc using Pandoc.
* `pom.xml`: Maven configuration for building the site.
* `src/docs/asciidoc/`: Directory for AsciiDoc source files and custom HTML injections.

## Build Instructions

To build the static site locally, ensure you have Java and Maven installed, then run:

```bash
mvn clean generate-resources
