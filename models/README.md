# XGBoost model card

The [original model](https://github.com/chiba1sonny/PGV-Prediction-Streamlit-demo/blob/4f742a907104256c1ee006e5ddcf41617913271d/model.json) is distributed unchanged. Its three features are Mw, Distance and Depth, in that order. The original training code fits logpgv. Inference uses a base-10 inverse transform.

The study reports 6,944 records across 32 Japanese earthquakes and 1,184 stations. A row-level split appears in the training script. Event independence and out-of-sample performance cannot be established from the saved model. The station correction applies only to the empirical equation.

Distances and depths follow the notebook convention of km and velocity is displayed in cm/s. Confirm unit conventions against the original training records before quantitative use. The model is a research demonstrator and provides no uncertainty interval.

Reference case with Mw 6, distance 50 and depth 10: log₁₀(PGV) ≈ 0.5600 and PGV ≈ 3.631 cm/s.

MIT License

Copyright (c) 2022 chiba1sonny

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
