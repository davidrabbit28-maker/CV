import cv2 as cv

foto = cv.imread("123.jpg")
foto2 = cv.imread("321.jpg")

# черно белая картинка
cb = cv.cvtColor(foto, cv.COLOR_BGR2GRAY)

# cv.imwrite("321.jpg", cb)

# инверсия

negative = cv.bitwise_not(foto2)

# # cv.imwrite("negative_cat_2.jpg", negative)

# # размытие

blur = cv.GaussianBlur(foto, (31, 31), 50)
# cv.imwrite("blur.jpg", blur)

mix = cv.divide(cb, 255 - blur, scale=50)

cv.imwrite("mixed.jpg", mix)