#  ML, Zot, Oras, K8s COECYS 2025 demo
## Install environment for train_model
In the train_model directory run:   
```
sudo apt install python3-pip
virtualenv env1
source env1/bin/activate
pip install -r requirements.txt --break-system-packages
```
## Deploy Zot
To deploy the model run the following commands:
```
ARM
kubectl create deployment zot --image=ghcr.io/project-zot/zot-linux-arm64:latest
INTEL
kubectl create deployment zot --image=ghcr.io/project-zot/zot:latest
kubectl expose deployment zot --port=5000 --target-port=5000 --type=ClusterIP
```
Expose Zot by running:
```
kubectl port-forward svc/zot 5000:5000 --address=0.0.0.0
```
To access the Zot dashboard browse this URL in your browser:
```
http://127.0.0.1:5000/home
```
## Install ORAS
To install ORAS run the following commands:
```
sudo apt install jq
/bin/bash install_oras.sh
```
## Push the model
To push the model and its artifacts run the following commands:
```
oras push --annotation "version=v1,event=coecys" --insecure localhost:5000/coecys/model:v1 scores.model scores.csv scores_processed.csv
```
If you want to check the manifest for the model run:
```
oras manifest show localhost:5000/coecys/model:v1 
```
## Deploy the serve container to access the model using a Flask API
For this run the following commands
To build the container:
```
/bin/bash build.sh <username_docker_hub>
```
To deploy the container to serve the model run:
```
kubectl apply -f model_serve.yaml
```
Access the API running:
```
kubectl port-forward svc/model-serve 6000:6000 --address=0.0.0.0
```
Request the API to get the inference or prediction:
```
curl --header "Content-Type: application/json" \
--request POST --data '{"data":[17,17,25]}' \
http://localhost:6000/predict
```