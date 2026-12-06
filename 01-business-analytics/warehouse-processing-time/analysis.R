# Run from the project directory. Install tidyverse first.

library(tidyverse)
data_path <- "data/E-commerce_Delivery_Shipping_Data_2026.csv"
if (!file.exists(data_path)) stop("Download the dataset from Kaggle and place the CSV in data/.")
df <- read.csv(data_path)
names(df)


cor.test(
  df$product_weight_kg,
  df$warehouse_processing_hours
)

cor.test(
  df$order_value_usd,
  df$warehouse_processing_hours
)


summary(aov(warehouse_processing_hours ~ order_priority, data = df))
summary(aov(warehouse_processing_hours ~ shipping_method, data = df))
summary(aov(warehouse_processing_hours ~ carrier, data = df))
summary(aov(warehouse_processing_hours ~ product_category, data = df))
summary(aov(warehouse_processing_hours ~ package_size, data = df))
summary(aov(warehouse_processing_hours ~ customer_segment, data = df))
summary(aov(warehouse_processing_hours ~ customer_city, data = df))


df$order_date <- as.Date(df$order_date)
df$weekday <- weekdays(df$order_date)
df$month <- format(df$order_date, "%m")


summary(aov(warehouse_processing_hours ~ weekday,data = df))


summary(aov(warehouse_processing_hours ~ month,data = df))


model <- lm(
  warehouse_processing_hours ~
    order_priority +
    carrier +
    warehouse_id +
    product_weight_kg +
    order_value_usd +
    package_size +
    product_category +
    shipping_method,
  data = df
)

summary(model)


model_simple <- lm(
  warehouse_processing_hours ~ order_priority,
  data = df
)

summary(model_simple)


df$order_priority <- factor(
  df$order_priority,
  levels = c("Low", "Normal", "High", "Urgent")
)
ggplot(df, aes(x = order_priority, y = warehouse_processing_hours)) +
  geom_boxplot() +
  labs(
    title = "Warehouse Processing Hours by Order Priority",
    x = "Order Priority",
    y = "Warehouse Processing Hours"
  )


ggplot(df, aes(x = warehouse_processing_hours)) +
  geom_histogram(bins = 30) +
  labs(
    title = "Warehouse Processing Time Varies Widely Across Orders",
    x = "Warehouse Processing Hours",
    y = "Number of Orders"
  )


model_priority <- lm(warehouse_processing_hours ~ order_priority, data = df)
model_carrier <- lm(warehouse_processing_hours ~ carrier, data = df)
model_warehouse <- lm(warehouse_processing_hours ~ warehouse_id, data = df)
model_weight <- lm(warehouse_processing_hours ~ product_weight_kg, data = df)
model_value <- lm(warehouse_processing_hours ~ order_value_usd, data = df)
model_package <- lm(warehouse_processing_hours ~ package_size, data = df)
model_category <- lm(warehouse_processing_hours ~ product_category, data = df)
model_shipping <- lm(warehouse_processing_hours ~ shipping_method, data = df)


driver_r2 <- data.frame(
  Driver = c(
    "Order Priority",
    "Carrier",
    "Warehouse",
    "Product Weight",
    "Order Value",
    "Package Size",
    "Product Category",
    "Shipping Method"
  ),
  R2 = c(
    summary(model_priority)$r.squared,
    summary(model_carrier)$r.squared,
    summary(model_warehouse)$r.squared,
    summary(model_weight)$r.squared,
    summary(model_value)$r.squared,
    summary(model_package)$r.squared,
    summary(model_category)$r.squared,
    summary(model_shipping)$r.squared
  )
)

driver_r2
driver_r2$R2_percent <- driver_r2$R2 * 100
ggplot(driver_r2, aes(x = reorder(Driver, R2_percent), y = R2_percent)) +
  geom_col() +
  coord_flip() +
  labs(
    title = "Order Priority Dominates Processing-Time Variation",
    x = NULL,
    y = "Variance Explained (%)"
  )


priority_pred <- df %>%
  group_by(order_priority) %>%
  summarise(
    Processing_Hours = mean(warehouse_processing_hours, na.rm = TRUE)
  ) %>%
  rename(Priority = order_priority)
priority_pred$Priority <- factor(
  priority_pred$Priority,
  levels = c("Low", "Normal", "High", "Urgent")
)


ggplot(priority_pred,
       aes(x = Priority, y = Processing_Hours)) +
  geom_col() +
  geom_text(
    aes(label = paste0(round(Processing_Hours, 1), " hrs")),
    vjust = -0.4
  ) +
  labs(
    title = "Priority Levels Define Distinct Processing Expectations",
    x = "Order Priority",
    y = "Expected Processing Hours"
  ) +
  ylim(0, 30)


model_compare2 <- data.frame(
  Model = c("Priority Only", "Full Model"),
  Adjusted_R2 = c(summary(model_simple)$adj.r.squared, summary(model)$adj.r.squared)
)

ggplot(model_compare2,
       aes(x = Model, y = Adjusted_R2 * 100)) +
  geom_col() +
  geom_text(
    aes(label = paste0(round(Adjusted_R2 * 100, 2), "%")),
    vjust = -0.4
  ) +
  labs(
    title = "Additional Variables Add Almost No Explanatory Power",
    x = NULL,
    y = "Adjusted R-squared (%)"
  ) +
  ylim(0, 50)
