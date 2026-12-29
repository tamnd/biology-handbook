---
title: Pepsinogen có ổ khoá riêng
source: content/M1-proteins-and-enzymes/15-switching-enzymes-on-and-off/05-pepsinogen-has-its-own-lock.md
source_hash: "72d0c510"
translator: agent:m1-ch15
reviewed_by: ""
---

Thành dạ dày của bạn có những cái hốc, và ở đáy hốc là những tế bào chứa đầy những [[secretory-granule>|hạt]] tròn nhỏ. Mỗi hạt đầy một protein sẵn sàng được gửi ra ngoài. Nó chỉ cách pepsin một bước, và pepsin cắt protein thành từng mẩu. Tế bào bao quanh nó thì làm bằng protein. Thứ giữ cho hai bên không động đến nhau là một mẩu dài 44 amino acid.

## Một chuỗi có một mẩu thừa

Năm 1938, Roger Herriott nuôi được tinh thể của protein này từ lớp lót dạ dày lợn. Các tinh thể ấy không cắt protein. Trong acid chúng biến thành pepsin, và chính pepsin làm sự biến đổi này nhanh lên. Từ 15 đến 20 phần trăm nitrogen của protein tách ra trên đường đi [@herriott1938]. Vậy enzyme hoạt động *nhỏ hơn* enzyme không hoạt động. Một thứ gì đó bị lấy đi.

::: definition def:m1-15-zymogen (Zymogen) {lean="none: a name of a kind of protein"}
**Zymogen** là một protein không có hoạt tính, hoặc hầu như không có, và trở thành enzyme khi một hay vài liên kết peptide của nó bị cắt. Phần bị cắt đi là *phần pro*.
:::

Một cái tên có *-ogen* ở cuối thường báo hiệu một zymogen: pepsinogen cho pepsin, trypsinogen cho trypsin. Quy tắc này có chỗ hở, vì glycogen là kho đường chứ không phải zymogen.

Pepsinogen của lợn có 370 amino acid. 44 amino acid đầu là phần pro, và 326 amino acid còn lại là pepsin [@hartsuck1992]. Hãy trở lại @fig:m1-15-opening-plate. Thân của enzyme gần như giống nhau trong cả hai bức tranh, và cái khe đã có đó trước nhát cắt. Enzyme đã làm xong. Phần pro nằm trong khe như cái nút trong cổ chai, và không gì khác vào được.

## Cái gì giữ nắp, và cái gì thả nó ra

Pepsin làm việc với hai aspartate ở đáy khe, số 32 và số 215. Trong pepsinogen, một lysine của phần pro, số 36, vươn xuống giữa chúng. Trong mục 3PSG, nitrogen của nó cách một oxygen của aspartate thứ nhất \qty{0.32}{nm} và cách một oxygen của aspartate thứ hai \qty{0.29}{nm}. Đây là một [[ionic-bond|liên kết ion]] ở mỗi bên. Hai mạch bên đáng lẽ phải cắt thì đang giữ một lysine.

Phần còn lại của phần pro được giữ theo cùng cách ấy. Nó có 13 mạch bên base và chỉ 3 mạch bên acid. Phần pepsin có 43 mạch bên acid và chỉ 4 mạch bên base. Chúng tôi đếm cả hai từ trình tự trong tệp toạ độ. Trong một dung dịch trung tính, bên này dương, bên kia âm, và chúng dính vào nhau.

Bây giờ hãy hạ pH. Một mạch bên acid nhận một proton và mất điện tích. Các mạch bên base giữ nguyên điện tích của mình, và những điện tích dương của phần pro không còn gì để bám vào.

::: example ex:m1-15-lid-charges (Bao nhiêu mạch bên acid còn mang điện?)
pKa trung bình của aspartate trong các protein đã gấp là 3,5 [@grimsley2009]. [[henderson-hasselbalch-equation|Phương trình Henderson-Hasselbalch]] cho phần đã mất proton và mang điện tích:

$$\frac{1}{1 + 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}}$$

*Ở pH 6,5:* $1/(1 + 10^{-3}) = 0.999$. Cứ một nghìn thì chỉ một không mang điện.

*Ở pH 1,7,* là pH của một dạ dày người lúc rỗng [@dressman1990]: $1/(1 + 10^{1.8}) = 1/64 = 0.016$. Trong 43 mạch bên acid, tính trung bình chưa tới một chuỗi mang điện, $43 \times 0.016 = 0.7$.

pKa thật của mỗi mạch bên phụ thuộc vào các láng giềng của nó. Hai aspartate trong khe nằm xa giá trị trung bình. Vậy đây là một ước lượng cho cả đám đông, chứ không phải cho một chuỗi riêng.
:::

@fig:m1-15-pepsinogen-steps cho thấy điều gì tiếp theo.

::: mechanism mech:m1-15-pepsinogen (Pepsinogen trở thành pepsin)
1. *Được giữ.* Gần pH 7, phần pro mang điện dương nằm trên cái thân mang điện âm và lấp đầy khe.
2. *Thả ra.* Trong acid, các nhóm carboxylate nhận proton. Các liên kết ion đứt, và phần pro nhấc lên khỏi khe.
3. *Cắt.* Cái khe đã mở cắt phần pro, trước hết sau amino acid 16 rồi sau amino acid 44 [@lin1995].
4. *Đi xa.* Các mẩu trôi đi. Đầu mới của chuỗi dời đi khoảng \qty{4}{nm} và trở thành một sợi của thân [@hartsuck1992]. Bây giờ pepsin này cắt những chuỗi khác, và cắt cả những pepsinogen khác.

::: figure fig:m1-15-pepsinogen-steps {fig=m1-15-pepsinogen-steps width=1 alt="Bốn ô với một thân màu mận có một cái khe ở trên. Một: một sợi màu cam có ba dấu cộng nằm trong khe, được các dấu trừ của thân giữ lại. Hai: các dấu trừ đã mất, ở chỗ chúng là những đĩa nhỏ ghi chữ H, và sợi màu cam đã nhấc ra ngoài. Ba: sợi bị cắt ở hai chỗ, ghi là 16 và 44. Bốn: hai mẩu màu cam trôi đi, và khe giữ một chuỗi màu xám."}
Pepsinogen thức dậy. Màu cam là phần pro. Các dấu cộng và dấu trừ là điện tích, và H là một proton đã được nhận vào. Các con số là chỗ của những nhát cắt. Hình không theo tỉ lệ.
:::
:::

Bước 1 và bước 4 được nhìn thấy trong tinh thể [@james1986; @sielecki1991]. Bước 2 và bước 3 được suy ra từ các thí nghiệm trong dung dịch: không ai có bức ảnh nào của cái nắp lúc nó đang nhấc lên.

## Ai cắt nhát đầu tiên?

Bước 3 có một câu đố bên trong. Pepsin làm sự biến đổi của pepsinogen nhanh lên. Nhưng pepsin đầu tiên đến từ đâu?

::: evidence ev:m1-15-who-cuts (Một pepsinogen có tự cắt mình được không?)
*Câu hỏi.* Mỗi pepsinogen bị một pepsin đã có sẵn cắt, hay một phân tử tự cắt được phần pro của chính nó?

*Phương pháp.* Jean Marciniszyn và các cộng sự cho pepsinogen vào acid và theo dõi nó biến đổi nhanh đến đâu, ở các nồng độ khác nhau [@marciniszyn1976].

*Đối chứng.* Cũng như thế nhưng có pepstatin, một phân tử nhỏ chặn trung tâm hoạt động, và có nhiều globin, một protein khác để cắt.

*Kết quả.* Dưới pH 3, và với ít hơn \qty{1}{mg/mL}, cùng một phần pepsinogen biến đổi trong mỗi giây, dù nồng độ là bao nhiêu. Pepstatin và globin làm sự biến đổi chậm lại.

*Loại trừ.* Rằng hai phân tử phải gặp nhau ở bước đầu này. Nếu phải gặp nhau, thì trong dung dịch loãng hơn, mỗi phân tử đã biến đổi chậm hơn. Phép đối chứng cho thấy trung tâm hoạt động của pepsinogen làm việc cắt.

*Còn bỏ ngỏ.* Bài báo nói về những dung dịch loãng dưới pH 3. Trong những hỗn hợp khác, pepsin đã sẵn sàng cũng làm một phần công việc [@sanny1975; @hartsuck1977].
:::

Đây là phép thử bậc của một phản ứng từ Tập F2, Chương 12: một phản ứng bậc một có cùng [[half-life|thời gian bán huỷ]] ở mọi nồng độ.

::: check chk:m1-15-first-order
Ở pH 2, một nửa của một dung dịch pepsinogen loãng đã biến đổi sau thời gian $t$. Bạn pha loãng nó mười lần và bắt đầu lại. Khi nào một nửa của nó đã biến đổi, nếu mỗi phân tử tự cắt mình? Câu trả lời sẽ khác thế nào nếu hai phân tử phải gặp nhau?
:::

## Trở lại những thi thể của Hunter

Ổ khoá này bảo vệ tế bào làm ra enzyme. Nhưng khi pepsin đã được tự do trong dạ dày, cái gì bảo vệ thành dạ dày? Trong một dạ dày sống, thành dạ dày làm ra một lớp gel chất nhầy và tiết hydrogencarbonate vào đó. Bề mặt dưới lớp gel luôn gần trung tính, và ở đó pepsin làm được ít việc. Lớp gel bị mòn đi không ngừng và phải được làm mới [@allen2005].

Một cơ thể đã chết không làm ra gel mới, trong khi acid và pepsin vẫn còn đó. Điều này khớp với những gì Hunter thấy ở những người chết khi đang khoẻ mạnh, không lâu sau một bữa ăn. Đây là cách đọc của chúng tôi, không phải của ông. "Nguyên lí sống" của Hunter, ít nhất là một phần, là một lớp nhầy phải tốn công mới giữ được.
