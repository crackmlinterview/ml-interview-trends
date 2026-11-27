---
title: How to explain neural network training in an ML interview
description: Backpropagation, optimizers, normalization, initialization and overfitting controls, explained with the formulas and code interviewers expect.
---
# How to explain neural network training in an ML interview

Training computes a loss on a batch, uses backpropagation to get the gradient of the loss with respect to every weight, and updates the weights with an optimizer. Normalization, initialization and regularization keep that process stable and stop overfitting.

## What interviewers ask

- Walk me through backpropagation.
- What are vanishing and exploding gradients, and how do you fight them?
- Compare SGD with momentum, RMSProp and Adam.
- What does batch normalization do? How is layer normalization different?
- Why do we initialize weights carefully?
- Your model overfits. What do you do?
- Implement a forward and backward pass for a small network.

## A strong answer

**Backpropagation** is the chain rule applied layer by layer, reusing values from the forward pass. For a layer `z = W a + b`, `a_next = f(z)`, and an upstream gradient `g = dL/da_next`:

```
dL/dz = g * f'(z)
dL/dW = dL/dz  a^T        # outer product (per example)
dL/db = dL/dz
dL/da = W^T dL/dz         # passed to the previous layer
```

For softmax followed by cross-entropy, the gradient with respect to the logits simplifies to `p - y`.

```python
# one hidden layer, ReLU, mean squared error
z1 = X @ W1 + b1
a1 = np.maximum(0, z1)
out = a1 @ W2 + b2
d_out = 2 * (out - y) / len(y)
dW2 = a1.T @ d_out;  db2 = d_out.sum(0)
d_a1 = d_out @ W2.T
d_z1 = d_a1 * (z1 > 0)
dW1 = X.T @ d_z1;    db1 = d_z1.sum(0)
```

A good habit: verify gradients with a finite-difference check.

**Optimizers.**

| Optimizer | Update idea |
|---|---|
| SGD | `w -= lr * g` |
| Momentum | Keep a running average of gradients, move along it |
| RMSProp | Divide by a running average of squared gradients |
| Adam | Momentum plus RMSProp-style scaling, with bias correction |

Adam is a common default. SGD with momentum is also widely used and sometimes generalizes well with tuning. Use learning rate schedules (warmup then decay is common). The learning rate is usually the most important hyperparameter. Weight decay in AdamW is applied separately from the gradient step, which differs from adding an L2 term to the loss.

**Vanishing and exploding gradients.** Products of many Jacobians shrink or grow exponentially with depth. Sigmoid and tanh saturate, which shrinks gradients. Remedies: ReLU-family activations, residual connections, good initialization, normalization, and gradient clipping for exploding gradients.

**Initialization.** Weights should keep activation variance roughly constant across layers. Xavier/Glorot initialization suits tanh-like activations. He initialization (variance `2 / fan_in`) suits ReLU. Initializing all weights to the same value fails to break symmetry: every unit in a layer gets the same gradient and stays identical.

**Normalization.** Batch norm normalizes each feature over the batch, then applies a learned scale and shift. It uses running statistics at inference, so training and inference behave differently. Layer norm normalizes across features within one example, so it does not depend on batch size and is standard in transformers.

**Overfitting controls.** More data and augmentation, weight decay, dropout (scale at train or test time consistently), early stopping on validation loss, smaller models.

## Common mistakes

- Forgetting to switch off dropout and use running statistics in batch norm at inference.
- Saying batch norm "fixes internal covariate shift" as settled fact. Its benefits are still debated.
- Applying softmax and then a cross-entropy loss that already expects logits.
- Treating a bad loss as a model problem before checking learning rate and data.
- Not shuffling data or leaking validation data into training.
- Forgetting that dead ReLU units output zero gradient.

## Follow-up questions

- Why does a residual connection help gradient flow?
- How does batch size affect training and generalization?
- Why use a log-sum-exp trick in softmax?
- How would you debug a loss that does not decrease?
- What does gradient clipping do, and when is it needed?

## Practice with real questions

- [Neural network topic](https://crackmlinterview.com/topic/neural-network): reported questions on network internals.
- [Top deep learning questions](https://crackmlinterview.com/guides/top-deep-learning-interview-questions): a broader review of what gets asked.
- [Softmax topic](https://crackmlinterview.com/topic/softmax): numerically stable softmax and cross-entropy come up often.
- [Practice decks](https://crackmlinterview.com/practice): implement layers and training loops with tests.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
