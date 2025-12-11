
def U_23(circ, chain_20, chain_30, coupler):
    circ.cz(chain_20, coupler)
    circ.cz(chain_30, coupler)
    circ.swap(chain_20, coupler)
    circ.swap(coupler, chain_30)
    circ.swap(chain_20, coupler)
    circ.cy(chain_30, coupler)
    circ.cy(chain_20, coupler)
    
def U_12(circ, chain_10, chain_20, coupler):
    circ.cy(chain_20, coupler)
    circ.cy(chain_10, coupler)
    circ.swap(coupler, chain_10)
    circ.swap(chain_20, coupler)
    circ.swap(coupler, chain_10)
    circ.cx(chain_20, coupler)
    circ.cx(chain_10, coupler)

def U_31(circ, chain_30, chain_10, coupler):
    circ.swap(chain_30, coupler)
    circ.swap(coupler, chain_10)
    circ.swap(chain_30, coupler)
    circ.cx(chain_10, coupler)
    circ.cx(chain_30, coupler)
    circ.cz(chain_10, coupler)
    circ.cz(chain_30, coupler)

def incoming(circ, chain):
    if len(chain) < 2:
        print("Not Required for less than 2 qubits")
    
    else:
        chain.reverse()
        for q in range(len(chain)-1):
            # circ.z(chain[q])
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
            # circ.z(chain[q+1])