class Alphamodel:

    def probability_up(self,mid,micro,imbalance):
        edge = micro - mid
        prob_up = 0.5 + edge / 5 + imbalance*0.3

        if prob_up > 1:
            prob_up = 1
        if prob_up < 0:
            prob_up = 0
        return prob_up

    def expected_value(self, prob_up,gain,loss):
        return prob_up * gain + (1 - prob_up) * loss
