#confusion matrix

from scipy.integrate import simps
import matplotlib.pyplot as plt

class confusionMatrix:
  def __init__(self):
    self.matrix = [[0, 0],
                   [0, 0]]
    self.n_samples = 0
    self.true_positive = []
    self.false_positive = []

  def create(self, predicted, input, classes):
    if classes == None:
      classes = ['Positive', 'Negative']
    self.n_samples = len(input)
    for i in range(len(predicted)):
      if predicted[i] == classes[0] and input[i] == classes[0]:
        self.matrix[0][0] = self.matrix[0][0] + 1
        self.true_positive.append(self.matrix[0][0])
      elif predicted[i] == classes[0] and input[i] == classes[1]:
        self.matrix[0][1] = self.matrix[0][1] + 1
        self.false_positive.append(self.matrix[0][1])
      elif predicted[i] == classes[1] and input[i] == classes[0]:
        self.matrix[1][0] = self.matrix[1][0] + 1
      elif predicted[i] == classes[1] and input[i] == classes[1]:
        self.matrix[1][1] = self.matrix[1][1] + 1

  def accuracy(self):
    #Accuracy = (True Positives + True Negatives) / Total Samples
    return (self.matrix[0][0] + self.matrix[1][1]) / self.n_samples

  def precision(self):
    #tells how many sample predicted positive out of all correctly predicted image
    #Precision = True Positives / (True Positives + False Positives)
    return (self.matrix[0][0]) / (self.matrix[0][0] + self.matrix[0][1])

  def sensitivity(self):
    #Recall = True Positives / (True Positives + False Negatives)
    return (self.matrix[0][0]) / (self.matrix[0][0] + self.matrix[1][0])

  def f1_score(self):
    return (2 * self.precision() * self.sensitivity()) /  (self.precision() + self.sensitivity())

  def Specificity(self): #(True Negative Rate
    #Specificity = True Negatives / (True Negatives + False Positives)
    return self.matrix[1][1] / (self.matrix[1][1] + self.matrix[0][1])

  def FPR(self): #false positive rate
    #FPR = False Positives / (False Positives + True Negatives)
    return self.matrix[0][1] / (self.matrix[0][1] + self.matrix[1][1])

  def FNR(self): #false Negative rate
    #FNR = False Negatives / (False Negatives + True Positives)
    return self.matrix[1][0] / (self.matrix[1][0] + self.matrix[0][0])

  def viz_confusionMatrix(self):
    plt.imshow(self.matrix, cmap='YlOrRd')
    for i in range(2):
      for j in range(2):
        plt.text(i, j, self.matrix[i][j])
    plt.ylabel('Predicted'); plt.xlabel('Actual'); plt.title('Confusion Matrix'); plt.grid(False)
    plt.xticks([0, 1], labels=['Postive', 'Negative']); plt.yticks([0, 1], labels=['Postive', 'Negative'])
    plt.show();

  def ROC_curve(self): #Receiver Operating Characteristic (ROC) Curve
    #Plot the true positive rate against the false positive rate to understand the trade-off between sensitivity and specifici
    plt.style.use('seaborn-whitegrid')
    plt.plot(range(len(self.true_positive)), self.true_positive, label='True Positive')
    plt.plot(range(len(self.false_positive)), self.false_positive, label='False Positive')
    plt.legend(); plt.show();

  def AUC_ROC(self): #Area Under the ROC Curve
    min = len(self.true_positive)
    if len(self.false_positive) < min:
      min = len(self.false_positive)
    return simps(self.true_positive[:min], self.false_positive[:min])