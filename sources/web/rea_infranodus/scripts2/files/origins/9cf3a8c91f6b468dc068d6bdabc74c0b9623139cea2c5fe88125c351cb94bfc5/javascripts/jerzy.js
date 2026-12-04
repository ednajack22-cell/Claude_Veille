var VVector = function(elements) {
	this.elements = elements;
};

VVector.prototype.push = function(value) {
	this.elements.push(value);
};

VVector.prototype.map = function(fun) {
	return new VVector(this.elements.map(fun));
};

VVector.prototype.length = function() {
	return this.elements.length;
};

VVector.prototype.concat = function(x) {
	return new VVector(this.elements.slice(0).concat(x.elements.slice(0)));
};

VVector.prototype.abs = function() {
	var values = [];
	for (var i = 0; i < this.elements.length; i++) {
		values.push(Math.abs(this.elements[i]));
	}
	return new VVector(values);
};

VVector.prototype.dot = function(v) {
	var result = 0;
	for (var i = 0; i < this.length(); i++) {
		result = result + this.elements[i] * v.elements[i];
	}
	return result;
};

VVector.prototype.sum = function() {
	var sum = 0;
	for (var i = 0, n = this.elements.length; i < n; ++i) {
		sum += this.elements[i];
	}
	return sum;
};

VVector.prototype.log = function() {
	var result = new VVector(this.elements.slice(0));
	for (var i = 0, n = this.elements.length; i < n; ++i) {
		result.elements[i] = Math.log(result.elements[i]);
	}
	return result;
};

VVector.prototype.add = function(term) {
	var result = new VVector(this.elements.slice(0));
	if (term instanceof VVector) {
		for (var i = 0, n = result.elements.length; i < n; ++i) {
			result.elements[i] += term.elements[i];
		}
	} else {
		for (var i = 0, n = result.elements.length; i < n; ++i) {
			result.elements[i] += term;
		}
	}
	return result;
};

VVector.prototype.subtract = function(term) {
	return this.add(term.multiply(-1));
};

VVector.prototype.multiply = function(factor) {
	var result = new VVector(this.elements.slice(0));
	if (factor instanceof VVector) {
		for (var i = 0, n = result.elements.length; i < n; ++i) {
			result.elements[i] = result.elements[i] * factor.elements[i];
		}
	} else {
		for (var i = 0, n = result.elements.length; i < n; ++i) {
			result.elements[i] = result.elements[i] * factor;
		}
	}
	return result;
};

VVector.prototype.pow = function(p) {
	var result = new VVector(this.elements.slice(0));
	if (p instanceof VVector) {
		for (var i = 0, n = result.elements.length; i < n; ++i) {
			result.elements[i] = Math.pow(result.elements[i], p.elements[i]);
		}
	} else {
		for (var i = 0, n = result.elements.length; i < n; ++i) {
			result.elements[i] = Math.pow(result.elements[i], p);
		}
	}
	return result;
};

VVector.prototype.mean = function() {
	var sum = 0;
	for (var i = 0, n = this.elements.length; i < n; ++i) {
		sum += this.elements[i];
	}
	return sum / this.elements.length;
};

VVector.prototype.median = function() {
	var sorted = this.sort();
	var middle = Math.floor(sorted.length() / 2);
	if (sorted.length() % 2) {
		return sorted.elements[middle];
	} else {
		return (sorted.elements[middle - 1] + sorted.elements[middle]) / 2;
	}
};

VVector.prototype.q1 = function() {
	var sorted = this.sort();
	var middle = Math.floor(sorted.length() / 2);
	var e = sorted.slice(0, middle);
	console.log(e);
	return e.median();
};

VVector.prototype.q3 = function() {
	var sorted = this.sort();
	var middle = Math.ceil(sorted.length() / 2);
	var e = sorted.slice(middle);
	return e.median();
};

VVector.prototype.slice = function(start, end) {
    if (typeof end === "undefined") {
        return new VVector(this.elements.slice(start));
    } else {
    	return new VVector(this.elements.slice(start, end));
    }
};


VVector.prototype.sortElements = function() {
	var sorted = this.elements.slice(0);
	for (var i = 0, j, tmp; i < sorted.length; ++i) {
		tmp = sorted[i];
		for (j = i - 1; j >= 0 && sorted[j] > tmp; --j) {
			sorted[j + 1] = sorted[j];
		}
		sorted[j + 1] = tmp;
	}
	return sorted;
};

VVector.prototype._ecdf = function(x) {
	var sorted = this.sortElements();
	var count = 0;
	for (var i = 0; i < sorted.length && sorted[i] <= x; i++) {
		count++;	
	}
	return count / sorted.length;
};

VVector.prototype.ecdf = function(arg) {
	if (arg instanceof VVector) {
		var result = new VVector([]);
		for (var i = 0; i < arg.length(); i++) {
			result.push(this._ecdf(arg.elements[i]));
		}
		return result;
	} else {
		return this._ecdf(arg);
	}
};

VVector.prototype.sort = function() {
	return new VVector(this.sortElements());
};

VVector.prototype.min = function() {
	return this.sortElements()[0];
};

VVector.prototype.max = function() {
	return this.sortElements().pop();
};

VVector.prototype.toString = function() {
	return "[" + this.elements.join(", ") + "]";
};

/*
 * unbiased sample variance
 */

VVector.prototype.variance = function() {
	return this.ss() / (this.elements.length - 1);
};

/*
 * biased sample variance
 */

VVector.prototype.biasedVariance = function() {
	return this.ss() / this.elements.length;
};

/*
 * corrected sample standard deviation
 */

VVector.prototype.sd = function() {
	return Math.sqrt(this.variance());
};

/*
 * uncorrected sample standard deviation
 */

VVector.prototype.uncorrectedSd = function() {
	return Math.sqrt(this.biasedVariance());
};

/*
 * standard error of the mean
 */

 VVector.prototype.sem = function() {
 	return this.sd() / Math.sqrt(this.elements.length);
 };

/*
 * total sum of squares
 */

VVector.prototype.ss = function() {
	var m = this.mean();
	var sum = 0;
	for (var i = 0, n = this.elements.length; i < n; ++i) {
		sum += Math.pow(this.elements[i] - m, 2);
	}
	return sum;
};

/*
 * residuals
 */

VVector.prototype.res = function() {
	return this.add(-this.mean());
};




Sequence.prototype = new VVector();

Sequence.prototype.constructor = Sequence;

function Sequence(min, max, step) {
	this.elements = [];
	for (var i = min; i <= max; i = i + step) {
		this.elements.push(i);
	}
};


var MMisc = function() {};

/*
 * error function
 */

MMisc.erf = function(z) {
	var term;
	var sum = 0;
	var n = 0;
	do {
		term = Math.pow(-1, n) * Math.pow(z, 2 * n + 1) / this.fac(n) / (2 * n + 1);
		sum = sum + term;
		n++;
	} while (Math.abs(term) > 0.000000000001);
	return sum * 2 / Math.sqrt(Math.PI);
};

/*
 * gamma function
 */


var NNormal = function(mean, variance) {
	this.mean = mean;
	this.variance = variance;
};

NNormal.prototype._de = function(x) {
	return (1 / (Math.sqrt(this.variance) * (Math.sqrt(2 * Math.PI)))) 
		* Math.exp(-(Math.pow(x - this.mean, 2)) / (2 * this.variance))
};

NNormal.prototype._di = function(x) {
	return 0.5 * (1 + MMisc.erf((x - this.mean) / (Math.sqrt(this.variance) * Math.sqrt(2))));
};

NNormal.prototype.dens = function(arg) {
	if (arg instanceof VVector) {
		result = new VVector([]);
		for (var i = 0; i < arg.length(); ++i) {
			result.push(this._de(arg.elements[i]));
		}
		return result;
	} else {
		return this._de(arg);
	}
};

NNormal.prototype.distr = function(arg) {
	if (arg instanceof VVector) {
		result = new VVector([]);
		for (var i = 0; i < arg.length(); ++i) {
			result.push(this._di(arg.elements[i]));
		}
		return result;
	} else {
		return this._di(arg);
	}
};



var Kolmogorov = function() {};

Kolmogorov.prototype._di = function(x) {
	var term;
	var sum = 0;
	var k = 1;
	do {
		term = Math.exp(-Math.pow(2 * k - 1, 2) * Math.pow(Math.PI, 2) / (8 * Math.pow(x, 2)));
		sum = sum + term;
		k++;
	} while (Math.abs(term) > 0.000000000001);
	return Math.sqrt(2 * Math.PI) * sum / x;
};

Kolmogorov.prototype.distr = function(arg) {
        if (arg instanceof VVector) {
                result = new VVector([]);
                for (var i = 0; i < arg.length(); ++i) {
                        result.push(this._di(arg.elements[i]));
                }
                return result;
        } else {
                return this._di(arg);
        }
};


var Nonparametric = function() {};

/*
 * Two-sample Kolmogorov-Smirnov test
 */

Nonparametric.kolmogorovSmirnov = function(x, y) {
	var all = new VVector(x.elements.concat(y.elements)).sort();
	var ecdfx = x.ecdf(all);
	var ecdfy = y.ecdf(all);
	var d = ecdfy.subtract(ecdfx).abs().max(); // suprenum function
	var n = (x.length() * y.length()) / (x.length() + y.length());
	var ks = Math.sqrt(n) * d; // D 
	var p = 1 - new Kolmogorov().distr(ks);
	var cr1 = 1.358 * Math.sqrt(1/n) // critical value 1
	var cr2 = Math.sqrt(3.69 * (1/x.length())) // critical value 2

	// if d < critical value, the null hypothesis (that the 2 samples are drawn from the same distribution) is not rejected

	return {
		"d": d,
		"ks": ks,
		"p": p,
		"n": n,
		"cr1": cr1,
		"cr2": cr2
	};
}


/* 
    let infra = networkStructurePanel.getDistDegreeVVector()
    let ideal = []
    for (let i = 0; i < infra.length; i++) {
        ideal[i] = Math.pow(i+1,-2)
    }
    infra = sorted_array(infra)
    for (let i in infra) {
        infra[i] = infra[i][1]
    }
    let infra_max = Math.max(...infra)
    for (let i = 0; i < infra.length; i++) {
        infra[i] = infra[i]/infra_max
    }

    infrav = new VVector(infra)
    idealv = new VVector(ideal)

    console.log(JSON.stringify(new Nonparametric.kolmogorovSmirnov(infrav, idealv), null, 4));


*/
