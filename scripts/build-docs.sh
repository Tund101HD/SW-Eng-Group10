#!/usr/bin/env sh
# Builds both requirement documents into output/site/.
# They are separate StrictDoc projects because their IDs overlap
# (A-01, TBD-01, ...) and StrictDoc UIDs must be unique per project.
set -eu
SD="${STRICTDOC:-strictdoc}"

rm -rf output
"$SD" export "Developer - CampusNavigator" --config strictdoc_config.py \
  --project-title "CampusNavigator – our SRS (RE team)" \
  --formats html --output-dir output/build/campusnavigator
"$SD" export "Client - DHBW Coach" --config strictdoc_config.py \
  --project-title "DHBW Coach – requirements list (customer view)" \
  --formats html --output-dir output/build/dhbw-coach

mkdir -p output/site
mv output/build/campusnavigator/html output/site/campusnavigator
mv output/build/dhbw-coach/html output/site/dhbw-coach
cp site/index.html output/site/index.html

# Markdown in the team's table layout (for exchanging with the other teams)
PY="${PYTHON:-python3}"
"$PY" tools/sdoc2md.py "Developer - CampusNavigator/SRS_CampusNavigator.sdoc" -o output/site/export/SRS_CampusNavigator.md
"$PY" tools/sdoc2md.py "Client - DHBW Coach/RE-Doc_04_Requirements_List.sdoc" -o output/site/export/RE-Doc_04_Requirements_List.md
echo "Site built in output/site"
