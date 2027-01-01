# Deep Learning: Extra Reading

Short summaries of topics outside the core curriculum. No notebooks are planned for them.

## Deep Learning Fundamentals

- **Introduction to Deep Learning**: Layered networks that learn their own features.
- **Weight Initialization**: Xavier and He schemes keep signals in range.

## Neural Networks

- **Perceptron**: A single linear threshold unit.
- **Universal Approximation**: One hidden layer can approximate any continuous function on a bounded set.

## Backpropagation

- **Computational Graphs**: Operations as nodes, used to apply the chain rule.
- **Automatic Differentiation**: Exact derivatives computed from the program.

## Optimization Algorithms

- **SGD and Mini Batches**: Update from small random batches.
- **Momentum and Nesterov**: Accumulated velocity smooths updates.
- **AdaGrad and RMSProp**: Per-parameter learning rates.
- **Learning Rate Schedules**: Warm up, then decay.
- **Optimizer Comparison**: AdamW is a good default; SGD with momentum can generalise well.

## Regularization

- **Overfitting in Deep Networks**: Watch the gap between training and validation loss.
- **L1 and L2 Weight Decay**: Penalise large weights.
- **Early Stopping and Data Augmentation**: Stop on validation loss; vary the training data.

## Convolutional Neural Networks

- **CNN Architecture Basics**: Stacked convolutions widen the receptive field.
- **LeNet AlexNet and VGG**: The early landmark architectures.
- **ResNet**: Skip connections make very deep networks trainable.
- **Inception and EfficientNet**: Multi-scale filters and balanced scaling.

## Recurrent Neural Networks

- **RNN Fundamentals**: A hidden state carries information along a sequence.
- **Backpropagation Through Time**: Unroll the network, then backpropagate.
- **Sequence to Sequence**: An encoder and decoder map one sequence to another.

## LSTM GRU

- **GRU**: A lighter gated unit than the LSTM.
- **LSTM vs GRU Comparison**: Similar quality; the GRU has fewer parameters.

## Transformers

- **Positional Encoding**: Adds word order to attention.
- **Encoder and Decoder**: The two halves of the Transformer.
- **BERT and GPT Families**: Bidirectional encoders versus autoregressive decoders.
- **Transformer from Scratch**: Build each block yourself to learn the shapes.

## Attention Mechanisms

- **Attention Fundamentals**: Weighted focus on the relevant inputs.
- **Self and Cross Attention**: Attend within one sequence or across two.
- **Efficient Attention**: Reduce the quadratic cost with sparsity or faster kernels.

## Computer Vision

- **Image Processing Basics**: Pixels, channels, filters and resizing.
- **Image Classification**: One label per image.
- **Object Detection**: Boxes and labels for each object.
- **Image Segmentation**: A label for every pixel.
- **Vision Transformers**: Transformers applied to image patches.

## Natural Language Processing

- **Text Preprocessing**: Normalise and split text.
- **Bag of Words and TF IDF**: Sparse counts weighted by rarity.
- **Word Embeddings**: Dense vectors that capture meaning.
- **Text Classification**: Assign categories to text.
- **Named Entity Recognition**: Find names, places and other entities.
- **Machine Translation**: Sequence generation across languages.

## Autoencoders

- **Vanilla Autoencoders**: Compress and reconstruct; reconstruction error flags anomalies.
- **Denoising and Sparse Autoencoders**: Constraints that force useful features.
- **Variational Autoencoders**: A probabilistic latent space you can sample.

## GANs

- **GAN Fundamentals**: A generator competes with a discriminator.
- **DCGAN**: A convolutional GAN design.
- **Conditional GAN**: Generate according to a label.
- **CycleGAN and StyleGAN**: Unpaired translation and style control.
- **GAN Training Challenges**: Mode collapse and instability.

## Diffusion Models

- **Diffusion Fundamentals**: Learn to reverse gradual noising.
- **DDPM**: The standard denoising diffusion formulation.
- **Latent Diffusion**: Diffuse in a compressed space to save compute.
- **Guidance and Conditioning**: Steer generation with text or labels.

## PyTorch

- **PyTorch Tensors**: Arrays with GPU and gradient support.
- **Modules and Layers**: Compose networks from `nn.Module`.
- **Saving and Loading Models**: Save the `state_dict` rather than the object.

## TensorFlow Keras

- **TensorFlow Basics**: Google's tensor and graph framework.
- **Keras Sequential and Functional APIs**: Two ways to define a model.
- **Keras Training and Callbacks**: `fit` with hooks for stopping and checkpoints.
- **Data Pipelines with Tf Data**: Streaming input pipelines.

[Back to Deep Learning](README.md)
