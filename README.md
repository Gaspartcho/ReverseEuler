# Reverse Euler

Python/SageMath Library made to solve the Inverse Euler-Lagrange problem.

Currently Implemented algorithms:

- Sarlet Method for 1D problems

## Installation

In order to run the code you will need to have SageMath installed.

There are many ways to install sage on your machine, but the recommended way here is to install it through a [conda](https://www.anaconda.com/download?installer=miniconda) environment:

```bash
conda create -n reverse_euler sage python=3.13
```

Once you have it installed, you can access install the library as a standard python package:

```bash
python -m pip install ./reverse_euler
```

Add `-e` to the above command if you want to install the library in "editable" mode (for development purposes).

## Usage

One installed you can directly import the library into your files.

```py
import reverse_euler
```

Alternatively, you can have a look at the [Jupyter Notebooks](./notebook/), where some examples are given. 

Note that that you do not need to follow the steps detailed in the **Installation** section in order to run the notebooks (given you have a working SageMath installation).


## TODO

- Finish making a proper documentation with Sphynx.
- Add create additional methods for solving the Reverse Euler Prog.
