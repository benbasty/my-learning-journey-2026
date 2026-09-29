# the main goal is to transform an oridnary language into something a neural network can understand
# remember the whole process is :
# raw text -> tiktoken -> token ids -> pytorch dataset -> sliding window input/target samples -> dataloader
# -> batch of token ids -> token embeddings + positional embeddings -> final input embeddings

import tiktoken
import torch
from torch.utils.data import Dataset, DataLoader

# 1. Dataset class definition (not sure if i need to remember this)
class GPTDataset(Dataset):

    def __init__(
        self,
        text,
        tokenizer,
        max_length,
        stride
    ):

        self.inputs = []
        self.targets = []

        token_ids = tokenizer.encode(text)

        for start in range(
            0,
            len(token_ids) - max_length,
            stride
        ):

            x = token_ids[
                start : start + max_length
            ]

            y = token_ids[
                start + 1 : start + max_length + 1
            ]

            self.inputs.append(
                torch.tensor(x, dtype=torch.long)
            )

            self.targets.append(
                torch.tensor(y, dtype=torch.long)
            )


    def __len__(self):
        return len(self.inputs)


    def __getitem__(self, index):
        return (
            self.inputs[index],
            self.targets[index]
        )
# 2. I got the raw text (i came up with my own set of raw text, something personal)
raw_text = """
My name is Ben and i am an AI LLM Engineer.
""" * 20

# 3. Now let's use tiktoken to tokenize the text (things start getting serious from here, must remember)
tokenizer = tiktoken.get_encoding("gpt2")
tokens_ids = tokenizer.encode("raw_text")

# 4. Lets set the pytorch dataset: we use the GTPDataset class to set the pytorch dataset (don't know if needed to be remembered)
max_length = 8
dataset = GPTDataset(
    text=raw_text,
    tokenizer=tokenizer,
    max_length=max_length,
    stride=max_length
)

# 5. Lets set the dataloader as well (don't know if needed to be remembered)
dataloader = DataLoader(
    dataset,
    batch_size=4,
    shuffle=False,
    drop_last=True
)

# 6. Get one batch
batch = next(iter(dataloader))
x, y = batch
print("Input IDs:")
print(x)

print("\nInput shape:")
print(x.shape)

print("\nTarget IDs:")
print(y)

print("\nTarget shape:")
print(y.shape)

# 7. token embeddings layer
vocab_size = 50257
embedding_dim = 256

token_embedding = torch.nn.Embedding(
    vocab_size,
    embedding_dim
)

# 8. Token embeddings
token_embeddings = token_embedding(x)

print("\nToken embedding shape:")
print(token_embeddings.shape)

# 9. positional embedding layer
context_length = 1024

position_embedding = torch.nn.Embedding(
    context_length,
    embedding_dim
)

# 10. position ids
positions = torch.arange(max_length)

print("\nPositions:")
print(positions)

# 11. Position embeddings
position_embeddings = position_embedding(
    positions
)

print("\nPosition embedding shape:")
print(position_embeddings.shape)

# 12. final imput embeddings
input_embeddings = (
    token_embeddings +
    position_embeddings
)

print("\nFinal input embedding shape:")
print(input_embeddings.shape)
