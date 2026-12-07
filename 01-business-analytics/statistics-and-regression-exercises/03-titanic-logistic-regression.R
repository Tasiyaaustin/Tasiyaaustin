# Run from the statistics-and-regression-exercises directory.

titanic <- read.csv("data/titanic.csv")

summary(titanic)

str(titanic)

colSums(is.na(titanic))

head(titanic)

barplot(table(titanic$Sex, titanic$Survived),
        beside = TRUE,
        legend = TRUE,
        xlab = "Sex",
        ylab = "Count",
        main = "Survival Status by Sex")

model <- glm(Survived ~ Sex,
             data = titanic,
             family = binomial)

summary(model)

exp(coef(model))
