raw_scores=['85', '90', '78', '92', '88', 'none','-6']
valid_scores=[]
skip=0
for r in raw_scores:
    try:
        score=float(r)
        if score<0 or score>100:
            skip+=1
            continue
    except ValueError:
        skip+=1
        continue
    valid_scores.append(score)
print(f'processed {len(raw_scores)} entries, {len(valid_scores)} valid, {skip} skipped')

total=0
higest=valid_scores[0]
lowest=valid_scores[0]    
for score in valid_scores:
    total+=score
    if score>higest:
        higest=score
    if score<lowest:
        lowest=score
print(f'average:{total/len(valid_scores):.2f}')
print(f'highest:{higest}')
print(f'lowest:{lowest}')

print('grade breakdown')
for score in valid_scores:
    if score>=90:
        grade='A'
    elif score>=80:
        grade='B'
    elif score>=70:
        grade='C'
    elif score>=60:
        grade='D'
    else:
        grade='F'
    print(f'{score:>6.1f} -> {grade}')

