# Run from the statistics-and-regression-exercises directory.

data(trees)

summary(trees)

str(trees)

colSums(is.na(trees))

head(trees)

plot(trees$Height, trees$Girth,
     xlab = "Height",
     ylab = "Girth",
     main = "Tree Girth vs Height")

tree_model <- lm(Girth ~ Height, data = trees)

summary(tree_model)
