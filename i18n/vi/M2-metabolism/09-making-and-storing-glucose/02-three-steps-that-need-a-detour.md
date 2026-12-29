---
title: Ba bước cần một đường vòng
source: content/M2-metabolism/09-making-and-storing-glucose/02-three-steps-that-need-a-detour.md
source_hash: "4894c3c2"
translator: agent:m2-ch09
reviewed_by: ""
---

Một hồng cầu gửi lactate của nó vào máu, như bạn đã thấy ở Chương 4. Một lát sau, một tế bào của gan nhận lactate này, và glucose đi ra ở phía bên kia. Trong [[cytosol>|bào tương]], tế bào gan có cùng mười enzyme của [[glycolysis|đường phân]] như hồng cầu. Để chúng chạy ngược lại thì có đủ không?

## Bảy bước quay được, ba bước thì không

Một enzyme làm một bước nhanh lên theo cả hai chiều, và khoảng cách đến cân bằng cho biết chiều nào thắng. Gần cân bằng, một thay đổi nhỏ là đủ để quay một bước. Ở xa, không thay đổi nào mà tế bào chịu được làm nổi việc đó.

::: example ex:m2-09-turn-a-steep-step (Gan có quay ngược được bước thứ ba không?)
Phosphofructokinase gắn phosphate thứ hai vào fructose 6-phosphate. Trong gan của chuột nhắt được ăn, ở 37 °C, $\Delta G$ của nó là \qty{-21.6}{kJ/mol}, tính từ các nồng độ đo được [@abekawa2026]. Để về tới không, tỉ số $Q$ giữa sản phẩm và cơ chất phải tăng lên $e^{x}$ lần, trong đó $x$ là năng lượng này chia cho $RT$. Ở 37 °C, $RT$ là \qty{2.58}{kJ/mol}. Vậy $x = 21.6/2.58 = 8.37$, và tỉ số phải tăng $e^{8.37}$ lần, tức khoảng 4 300 lần. Tế bào sẽ cần sản phẩm nhiều gấp hàng nghìn lần, hoặc ATP ít đi hàng nghìn lần.

Với isomerase, bước ngay trước nó, $\Delta G$ là \qty{-0.24}{kJ/mol}. Ở đây tỉ số phải tăng 10 %, và bước này quay chiều.
:::

Vậy bảy bước của đường phân nằm gần cân bằng và phục vụ cả hai chiều. Ba bước nằm xa cân bằng: bước đầu, bước thứ ba và bước cuối [@chandel2021b]. Ba bước này cần một đường về khác, với những enzyme khác và những chất trợ giúp khác. @fig:m2-09-side-by-side đặt hai con đường cạnh nhau.

::: figure fig:m2-09-side-by-side {fig=m2-09-side-by-side width=1 alt="Một cột tên từ glucose ở trên cùng đến pyruvate ở dưới cùng. Bên trái, các mũi tên đi xuống cho đường phân; bên phải, các mũi tên đứt nét đi lên cho tân tạo glucose. Giữa fructose 1,6-bisphosphate và phosphoenolpyruvate, một mũi tên hai chiều thay cho sáu bước chung, và một mũi tên hai chiều khác nối glucose 6-phosphate với fructose 6-phosphate. Ở ba chỗ, hai chiều dùng những mũi tên khác nhau: glucose với glucose 6-phosphate, fructose 6-phosphate với fructose 1,6-bisphosphate, và phosphoenolpyruvate với pyruvate. Đường vòng cuối đi qua oxaloacetate trong một khung ghi chất nền, và glucose được thả ra trong một khung ghi lưới nội chất. Những đồng xu đánh dấu ATP và GTP được trả hoặc kiếm được ở mỗi bước."}
Đi xuống ở bên trái là đường phân. Đi lên ở bên phải là tân tạo glucose. Mũi tên hai chiều là các bước gần cân bằng mà cả hai con đường dùng chung, tất cả là bảy. Ba đường vòng có bốn enzyme của riêng chúng. Một đồng xu là một ATP hoặc GTP cho mỗi glucose: dấu cộng nghĩa là kiếm được, dấu trừ nghĩa là phải trả.
:::

## Đường vòng thứ nhất: một carbon đi mượn

Bạn bắt đầu ở cuối hình, với pyruvate, và muốn tới phosphoenolpyruvate. Trên đường đi xuống, bước này làm ra một ATP và rất dốc. Đường lên cần hai enzyme, và @fig:m2-09-borrowed-carbon cho thấy mẹo của chúng.

::: mechanism mech:m2-09-borrowed-carbon (Từ pyruvate đến phosphoenolpyruvate)
1. *Chất lên.* Pyruvate carboxylase, trong chất nền của [[mitochondrion>|ti thể]], lấy một carbon từ bicarbonate, dạng hoà tan của carbon dioxide. Một ATP trả giá. Vitamin biotin mang carbon ấy trên enzyme.
2. *Nối vào.* Carbon ấy gắn vào carbon 3 của pyruvate. Kết quả là oxaloacetate, có bốn carbon.
3. *Dỡ xuống.* Phosphoenolpyruvate carboxykinase lại lấy đúng carbon ấy ra dưới dạng carbon dioxide. Hai electron của liên kết bị cắt ở lại.
4. *Trao tay.* Những electron này tạo một liên kết đôi giữa carbon 2 và carbon 3. Oxygen trên carbon 2 nhận một phosphate từ GTP. Sản phẩm là phosphoenolpyruvate.

::: figure fig:m2-09-borrowed-carbon {fig=m2-09-borrowed-carbon width=1 alt="Bốn khung. Một: pyruvate là một chuỗi ba đĩa tròn đánh số, bên cạnh là một enzyme giữ đĩa thứ tư, một carbon đi mượn. Hai: bốn đĩa đã nối với nhau, oxaloacetate. Ba: đĩa đi mượn rời ra dưới dạng carbon dioxide, và một cặp chấm ở lại chỗ carbon 3. Bốn: ba đĩa có một liên kết đôi giữa 2 và 3 và một đĩa ghi chữ P trên carbon 2, phosphoenolpyruvate."}
Một carbon đến rồi đi. Đĩa màu cam là carbon đi mượn, và các số là số của pyruvate. Cặp chấm trong khung thứ ba là những electron mà carbon rời đi để lại. Hình không theo tỉ lệ.
:::
:::

Việc mượn ấy có ích gì? Liên kết với carbon mới được làm bằng một ATP, và việc cắt nó giúp tạo ra liên kết đôi và gắn phosphate. Vậy hai lần trả, một ATP và một GTP, đẩy bước này lên trong hai phần, và mỗi phần đều xuôi dốc. Trong gan của chuột nhắt được ăn, $\Delta G$ là \qty{-3.5}{kJ/mol} cho phần đầu và \qty{-3.7}{kJ/mol} cho phần sau. Sau 16 giờ không ăn, cả hai đều dốc hơn, $-9.1$ và \qty{-5.3}{kJ/mol} [@abekawa2026].

Enzyme đầu chỉ làm việc trong chất nền, còn các bước tiếp theo diễn ra trong bào tương. Màng trong không cho oxaloacetate đi qua. Vậy nên tế bào biến nó thành malate, chất có một protein vận chuyển, rồi biến trở lại ở bên ngoài. Hoặc tế bào làm ra phosphoenolpyruvate ngay trong chất nền và gửi chất đó ra. Trong gan người, enzyme thứ hai có mặt gần như bằng nhau ở cả hai phòng, còn ở chuột cống thì chủ yếu trong bào tương [@modaressi1996].

## Đường vòng thứ hai và thứ ba: nước lấy phosphate

Từ phosphoenolpyruvate, tế bào đi ngược lên sáu bước chung đến fructose 1,6-bisphosphate. Ở đó con đường lại bị chặn.

- *Đường vòng thứ hai.* Fructose 1,6-bisphosphatase dùng nước cắt phosphate của carbon 1. Sản phẩm là fructose 6-phosphate, và một bước chung biến nó thành glucose 6-phosphate.
- *Đường vòng thứ ba.* Glucose 6-phosphatase dùng nước cắt phosphate cuối cùng, và glucose được tự do.

Trên đường đi xuống, mỗi phosphate này đến từ một ATP. Trên đường đi lên, chúng rời ra dưới dạng phosphate thường, và không ATP nào được làm ra. Chính vì thế các bước này chạy được: nước lấy một phosphate khỏi một phân tử đường thì xuôi dốc rất xa, còn trao phosphate ấy cho ADP thì ngược dốc.

Enzyme cuối có một căn phòng riêng. Nó nằm trong màng của [[endoplasmic-reticulum>|lưới nội chất]], mặt làm việc quay vào trong, và một protein vận chuyển đưa glucose 6-phosphate vào [@bansal2022]. Gan và thận có enzyme này. Cơ thì không [@chandel2021]. Vậy một tế bào cơ làm được glucose 6-phosphate, nhưng phosphate cứ gắn ở đó, và với các điện tích của nó phân tử này không ra ngoài được. Bây giờ bạn biết vì sao 400 gam trong các cơ đóng lại với não.

::: check chk:m2-09-count-the-enzymes
Hãy đếm các enzyme trên đường từ pyruvate lên đến glucose, không kể những protein chỉ giúp đi qua một màng. Bao nhiêu enzyme dùng chung với đường phân, và bao nhiêu thì không?
:::

## Cái gì nuôi được con đường này

Bất cứ thứ gì mà một tế bào biến được thành pyruvate hoặc thành một chất đứng sau trên con đường này đều có thể trở thành glucose.

::: compare cmp:m2-09-three-feeds (Ba nguồn nuôi glucose mới)
| | Lactate | Alanine | Glycerol |
| --- | --- | --- | --- |
| *Đến từ* | hồng cầu, cơ đang làm việc | protein của cơ | chất béo dự trữ |
| *Đi vào ở* | pyruvate, sau khi trao hai electron cho NAD | pyruvate, sau khi cho đi nhóm amino | dihydroxyacetone phosphate, ở nửa đường lên |
| *Số phân tử cho một glucose* | 2 | 2 | 2 |
| *ATP và GTP cho một glucose* | 6 | 6, và thêm nữa cho nitrogen | 2 |
| *Số đường vòng phải qua* | ba | ba | hai |
:::

Ở chín người sau một đêm không ăn, 12,6 micromol lactate đi vào máu trong một phút cho mỗi kilôgam, và một phần ba của nó đi tiếp vào glucose. Với alanine là 4,2 micromol, và hơn hai phần năm đi vào glucose [@consoli1990]. Glycerol chỉ cho khoảng 3 % glucose trong máu của 13 người sau một đêm, thế mà một nửa toàn bộ glycerol đi theo đường này [@nurjhan1986].

Cái gì không nuôi được nó? Các nhóm acetyl, thứ mà phần lớn một chất béo biến thành. Ở động vật, hai carbon đi vào [[citric-acid-cycle|chu trình Krebs]] dưới dạng một nhóm acetyl và hai carbon đi ra dưới dạng carbon dioxide, nên không còn carbon nào cho glucose. Chương 11, Đốt cháy chất béo, đi theo từng carbon này.

## Hai nửa có gặp nhau không?

Glycerol đi vào dưới dạng một phân tử đường ba carbon, dihydroxyacetone phosphate. Một enzyme chung biến một nửa của nó thành triose kia, và hai phân tử nối đuôi với đuôi thành một phân tử đường sáu carbon. Nếu điều này đúng, glycerol được đánh dấu phải để lại dấu ở cả hai nửa của glucose, với cùng một lượng và ở những chỗ mà bạn dự đoán được.

::: evidence ev:m2-09-two-halves (Dấu của glycerol nằm ở đâu?)
*Câu hỏi.* Glucose mới có được làm từ hai triose biến đổi qua lại lẫn nhau không?

*Phương pháp.* S. M. Cohen và cộng sự đặt tế bào gan sống của chuột cống vào ống của một nam châm ở 25 °C và cho chúng glycerol có carbon-13 ở cả hai đầu, carbon 1 và 3 [@cohen1979]. Carbon-13 đáp lại sóng vô tuyến, và mỗi chỗ trong glucose có một âm riêng. Vậy người ta có thể nghe trong khi glucose đang được làm ra.

*Đối chứng.* Cùng loại tế bào ấy với glycerol mang carbon-13 ở giữa. Lúc này dấu phải nằm ở carbon 2 và 5.

*Kết quả.* Từ glycerol được đánh dấu ở hai đầu, glucose có dấu ở các carbon 1, 3, 4 và 6. Hai nửa có cùng một lượng.

*Loại trừ.* Rằng một nửa của glucose được lấy từ một nguồn khác, hoặc glycerol bị cắt thành những mẩu nhỏ hơn trước. Khi đó các dấu sẽ không bằng nhau hoặc nằm ở những chỗ khác.

*Còn bỏ ngỏ.* Các tế bào này là của chuột cống.
:::

Vậy glucose là hai triose, nối nhau ở carbon 3 và 4. Trong đường phân, hai carbon này trở thành đầu acid của pyruvate, và trên đường về, đầu acid trở thành carbon 3 hoặc carbon 4.

::: check chk:m2-09-marked-pyruvate
Một tế bào gan nhận pyruvate được đánh dấu ở carbon methyl, số 3. Hãy bỏ qua các đường bên. Bạn tìm thấy dấu ở những carbon nào của glucose?
:::
