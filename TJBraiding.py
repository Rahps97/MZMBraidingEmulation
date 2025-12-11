
def U_23(circ, chain_20, chain_30):
    circ.swap(chain_20, chain_30)
    circ.x(chain_20)
    circ.cz(chain_20, chain_30)
    circ.x(chain_20)
    if chain_30 - chain_20 > 2:
        circ.barrier()
        circ.cx(chain_30, chain_20)
        for i in range(chain_30-1, chain_20+1, -1):
            circ.cx(i, i-1)
        circ.cz(chain_20+1, chain_20)
        for i in range(chain_20+1, chain_30-1):
            circ.cx(i+1,i)
        circ.cx(chain_30, chain_20)
    elif chain_30 - chain_20 > 1:
        circ.barrier()
        circ.cx(chain_30, chain_20)
        circ.cz(chain_20+1, chain_20)
        circ.cx(chain_30, chain_20)
    else:
        pass
    
def U_12(circ, chain_10, chain_20):
    circ.swap(chain_10, chain_20)
    circ.x(chain_10)
    circ.cz(chain_10, chain_20)
    circ.x(chain_10)
    if chain_20 - chain_10 > 2:
        circ.barrier()
        circ.cx(chain_20, chain_10)
        for i in range(chain_20-1, chain_10+1, -1):
            circ.cx(i, i-1)
        circ.cz(chain_10+1, chain_10)
        for i in range(chain_10+1, chain_20-1):
            circ.cx(i+1,i)
        circ.cx(chain_20, chain_10)
    elif chain_20 - chain_10 > 1:
        circ.barrier()
        circ.cx(chain_20, chain_10)
        circ.cz(chain_10+1, chain_10)
        circ.cx(chain_20, chain_10)
    else:
        pass

def U_31(circ, chain_30, chain_10):
    circ.swap(chain_30, chain_10)
    circ.x(chain_30)
    circ.cz(chain_30, chain_10)
    circ.x(chain_30)
    chain_20 = int(chain_30/2)
    circ.cx(chain_30, chain_10)
    if chain_30 - chain_20 > 2:
        circ.barrier()
        for i in range(chain_20-1, chain_10+1, -1):
            circ.cx(i, i-1)
        circ.cz(chain_10+1, chain_10)
        for i in range(chain_10+1, chain_20-1):
            circ.cx(i+1,i)
        circ.barrier()
        for i in range(chain_30-1, chain_20, -1):
            circ.cx(i, i-1)
        circ.cz(chain_20, chain_10)
        for i in range(chain_20, chain_30-1):
            circ.cx(i+1,i)
        circ.barrier()
    elif chain_30 - chain_20 > 1:
        circ.barrier()
        circ.cz(chain_10, chain_10+1)
        circ.barrier()
        circ.cx(chain_20+1, chain_20)
        circ.cz(chain_20, chain_10)
        circ.cx(chain_20+1, chain_20)
        circ.barrier()
    else:
        circ.barrier()
        circ.cz(chain_10, chain_20)
        circ.barrier()
    circ.cx(chain_30, chain_10)

def incoming(circ, chain):
    if len(chain) < 2:
        print("Not Required for less than 2 qubits")
    
    else:
        chain.reverse()
        for q in range(len(chain)-1):
            circ.cx(chain[q], chain[q+1])
            circ.h(chain[q])
            circ.cx(chain[q], chain[q+1])

def outgoing(circ, chain):
    if len(chain) < 2:
        print("Not Required for less than 2 qubits")
    
    else:
        for q in range(len(chain)-1):
            circ.cx(chain[q+1], chain[q])
            circ.h(chain[q+1])
            circ.cx(chain[q+1], chain[q])