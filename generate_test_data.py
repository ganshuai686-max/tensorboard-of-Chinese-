import tensorflow as tf
import math

logdir = "logs/test_data/test_experiment"
writer = tf.summary.create_file_writer(logdir)

with writer.as_default():
    for step in range(100):
        tf.summary.scalar("sine_wave", math.sin(step * 0.1), step=step)
        tf.summary.scalar("cosine_wave", math.cos(step * 0.1), step=step)

writer.flush()
print("Test data generated in 'logs/test_data' directory.")
