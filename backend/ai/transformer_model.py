import tensorflow as tf
from tensorflow.keras.layers import Dense, LayerNormalization, MultiHeadAttention
from tensorflow.keras.models import Model

class TransformerBlock(tf.keras.layers.Layer):

    def __init__(self,embed_dim,num_heads,ff_dim):

        super().__init__()

        self.att = MultiHeadAttention(num_heads=num_heads,key_dim=embed_dim)
        self.ffn = tf.keras.Sequential([
            Dense(ff_dim,activation="relu"),
            Dense(embed_dim),
        ])

        self.norm1 = LayerNormalization()
        self.norm2 = LayerNormalization()

    def call(self,inputs):

        attn_output = self.att(inputs,inputs)

        out1 = self.norm1(inputs + attn_output)

        ffn_output = self.ffn(out1)

        return self.norm2(out1 + ffn_output)