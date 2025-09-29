#!/bin/bash
#docker login -u $1
docker build -t $1/model_serve:coecys2025 .
#docker push $1/model_serve
