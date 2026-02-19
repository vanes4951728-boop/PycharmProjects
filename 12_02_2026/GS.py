class GlassnyeSlova:
    def gs(self,str1):
        gl=['а',"е","у","ё","и","я","о","э","ю","ы"]
        str1=str1.lower()
        words=str1.split(' ')
        # mywords=[]
        # for i in words:
        #     if len(i)>0 and i[0] in gl:
        #         mywords.append(i)
        mywords=[i for i in words if len(i)>0 and i[0] in gl]

        return mywords

# gl=GlassnyeSlova()
# print(gl.gs('Особенно хорошо отдыхать на юге не осенью'))
# ['особенно', 'отдыхать', 'юге', 'осенью']