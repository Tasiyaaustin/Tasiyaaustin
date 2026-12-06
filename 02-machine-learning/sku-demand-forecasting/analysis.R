# Evaluation code extracted from the supplied R Markdown. Run from project directory.
# Requires the original CSV outputs; see data/README.md.

weekly <- read.csv("data/weekly_sku_orders.csv", stringsAsFactors=FALSE)
panel <- read.csv("data/modeling_panel.csv", stringsAsFactors=FALSE)
pred <- read.csv("data/holdout_predictions.csv", stringsAsFactors=FALSE)
weekly$week <- as.Date(weekly$week)
panel$week <- as.Date(panel$week)
pred$week <- as.Date(pred$week)
c(weekly_rows=nrow(weekly), sku_count=length(unique(weekly$StockCode)),
  modeling_rows=nrow(panel), holdout_rows=nrow(pred))


weekly_totals <- aggregate(orders ~ week, weekly, sum)
plot(weekly_totals$week, weekly_totals$orders, type="l", lwd=2,
     col="#B55D3E", xlab="Week", ylab="SKU-order appearances",
     main="Weekly demand among the selected 100 SKUs")


score <- function(actual, predicted) {
  c(MAE=mean(abs(actual-predicted)),
    RMSE=sqrt(mean((actual-predicted)^2)),
    WAPE=100*sum(abs(actual-predicted))/sum(actual))
}
results <- rbind(
  "Last-week baseline"=score(pred$orders, pred$lag1),
  "Ridge regression"=score(pred$orders, pred$Ridge_prediction),
  "Random forest"=score(pred$orders, pred$RF_prediction)
)
round(results, 3)


barplot(results[,"WAPE"], horiz=TRUE, las=1,
        xlab="WAPE (%) — lower is better", main="13-week test performance",
        col=c("grey70", "#B55D3E", "#84998C"))


plot(pred$orders, pred$Ridge_prediction, pch=16, cex=.4,
     col=rgb(.68,.32,.2,.25), xlab="Observed orders per SKU-week",
     ylab="Predicted orders", main="Ridge regression — holdout")
abline(0,1,lty=2)
