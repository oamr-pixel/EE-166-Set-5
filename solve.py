import numpy as np
import ps_lib as ps

# Below is my code to convert each img from the pi from a .npz to a .png 

def to_png(npz_name, png_name):

    data = np.load(npz_name)["data"].astype(np.float32)

    # normalize image
    data = data - np.min(data)

    if np.max(data) != 0:
        data = data / np.max(data)

    ps.write_image(png_name, data)


# Q1 work

#images:
# q1-lens.png
# q1-uncovered.png
# q1-diffuser.png
# q1-setup.png (does not need to be converted, already a .png)

to_png("q1-lens.npz", "q1-lens.png")
to_png("q1-uncovered.npz", "q1-uncovered.png")
to_png("q1-diffuser.npz", "q1-diffuser.png")


# Q2 work

#images:
# q2-dark-frame.png
# q2-psf.png

to_png("q2-dark-frame.npz", "q2-dark-frame.png")
to_png("q2-psf.npz", "q2-psf.png")


# Q3 work

#images:
# q3-star-captured.png
# q3-star-deconvolved.png
# q3-heart-captured.png
# q3-heart-deconvolved.png
# q3-scene.png (does not need to be converted, already a .png)
# q3-scene-captured.png
# q3-scene-deconvolved.png

to_png("q3-star-captured.npz", "q3-star-captured.png")
to_png("q3-star-deconvolved.npz", "q3-star-deconvolved.png")

to_png("q3-heart-captured.npz", "q3-heart-captured.png")
to_png("q3-heart-deconvolved.npz", "q3-heart-deconvolved.png")

to_png("q3-hexagon-captured.npz", "q3-hexagon-captured.png")
to_png("q3-hexagon-deconvolved.npz", "q3-hexagon-deconvolved.png")

to_png("q3-scene-captured.npz", "q3-scene-captured.png")
to_png("q3-scene-deconvolved.npz", "q3-scene-deconvolved.png")