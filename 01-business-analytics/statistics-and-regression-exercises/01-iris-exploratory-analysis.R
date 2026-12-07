# Run from the statistics-and-regression-exercises directory.

data(iris)

summary(iris)

str(iris)

colSums(is.na(iris))

head(iris)

library(ggplot2)

ggplot(iris, aes(x = Sepal.Length,
                 y = Sepal.Width,
                 color = Species)) +
  geom_point() +
  labs(
    title = "Sepal Length vs Sepal Width by Species",
    x = "Sepal Length",
    y = "Sepal Width"
  )
