---
title: Độ dài của một vạch chưa biết
source: content/F7-laboratory-methods/07-gels/03-the-length-of-an-unknown-band.md
source_hash: "6472e510"
translator: agent:f7-ch07
reviewed_by: ""
---

Một đứa trẻ đứng cạnh khung cửa có những vạch bút chì. Các vạch ghi 110, 120 và 130 cm. Đỉnh đầu đứa trẻ nằm giữa hai vạch, gần 130 hơn một chút. Bạn nói "chừng 126", và bạn sẽ không nói "126,4". Đọc một bản gel cũng vậy, chỉ thêm một điều lạ: các vạch của thang chuẩn không cách đều nhau.

## Bước bằng nhau, số lần bằng nhau

Hãy nhìn lại thang chuẩn trong @fig:f7-07-opening-plate. Từ 2 000 đến 1 000 cặp base các vạch cách xa nhau, và từ 1 000 đến 500 cũng cách xa chừng ấy. Mỗi lần, độ dài giảm một nửa. Vậy ở khoảng giữa của gel, những quãng bằng nhau ứng với những *số lần* bằng nhau. Đó chính là điều logarit làm. Vẽ logarit của độ dài theo quãng đường, và khúc giữa của thang chuẩn gần như là một đường thẳng.

Đường này là một [[calibration-line|đường chuẩn]], như ở Chương 1. Độ dốc của nó đến từ thang chuẩn trong cùng bản gel, bằng phép [[least-squares|bình phương tối thiểu]] của Tập F4. Mỗi bản gel phải dựng lại đường này từ đầu.

::: example ex:f7-07-read-the-band (Một vạch chưa biết và khoảng của nó, với số đặt ra)
Năm vạch thang chuẩn của một bản gel nằm cách giếng những quãng sau.

| Cặp base | 3 000 | 2 000 | 1 500 | 1 000 | 500 |
| --- | --- | --- | --- | --- | --- |
| Quãng đường (mm) | 25,0 | 31,0 | 36,0 | 42,5 | 53,0 |

*Đường thẳng.* Bình phương tối thiểu cho $\log_{10} N = 4.165 - 0.02758\, d$, với $N$ là số cặp base và quãng đường $d$ tính bằng milimét.

*Vạch.* Nó đứng ở 32,0 mm. Vậy $\log_{10} N = 4.165 - 0.02758 \times 32.0 = 3.282$, và $N = 1916$.

*Chắc đến đâu?* Một vạch dày khoảng một milimét, nên ta đọc điểm giữa của nó chính xác đến chừng 0,5 mm. Các vạch của thang lệch khỏi đường thẳng của chính chúng nhiều nhất 0,3 mm. Lấy gộp cả hai là 0,8 mm. Trên đường thẳng, đó là $0.02758 \times 0.8 = 0.0221$, tức 1,052 lần.

*Khoảng* đi từ $1916/1.052 = 1821$ đến $1916 \times 1.052 = 2016$.

*Điều cần giữ lại.* Đoạn này dài khoảng 1 920 cặp base, và nói trung thực là từ 1 820 đến 2 020. Bản gel không phân biệt được 1 900 với 1 950.
:::

Hãy kiểm tra bằng cách thứ hai, chỉ dùng hai vạch láng giềng. Từ 2 000 đến 1 500 đường đi là 5 mm, nên một milimét ứng với 1,059 lần. Dưới vạch 2 000 một milimét là $2000/1.059 = 1889$. Kết quả này khớp trong phạm vi của khoảng.

@fig:f7-07-ladder-line cho thấy cùng phép đọc ấy bằng hình. Hãy để ý rằng sai số của quãng đường trở thành sai số tính theo *phần trăm*. Ở bất cứ đâu trên khúc thẳng, một milimét tốn khoảng 6,6 phần trăm. Đó là 33 cặp base ở 500, và 200 ở 3 000.

::: figure fig:f7-07-ladder-line {fig=f7-07-ladder-line width=1 alt="Đồ thị độ dài tính bằng cặp base, trên một trục có các bước bằng nhau cho các số lần bằng nhau, theo quãng đường tính bằng milimét. Bảy điểm của thang chuẩn đi xuống từ 10 000 ở 13,5 milimét đến 500 ở 53. Một đường thẳng chạy qua năm điểm từ 3 000 đến 500. Các điểm 5 000 và 10 000 nằm phía trên phần kéo dài đứt nét của nó, nơi đường cong xám uốn lên. Một dải tô màu ở 32 milimét dẫn tới một khoảng độ dài hẹp quanh 1 920."}
Thang chuẩn của ví dụ. Các điểm: vạch của thang. Đen: đường thẳng qua năm điểm trong số đó. Xám: quy tắc mà chương trình dùng để tạo bản gel. Nâu đỏ: vạch chưa biết cùng khoảng của nó.
:::

::: check chk:f7-07-read-another
Một vạch của cùng bản gel đứng ở 47,0 mm. Đường thẳng cho độ dài nào, và khoảng ứng với 0,8 mm là gì?
:::

## Nơi đường thẳng uốn cong

Bây giờ hãy thử đường thẳng với một vạch bạn đã biết. Vạch 10 000 cặp base của thang đứng ở 13,5 mm. Đường thẳng cho $10^{4.165 - 0.02758 \times 13.5} = 6200$, quá ít. Ở phần trên của gel, đường thẳng sai.

Hãy nhớ lại vì sao tấm lưới phân loại được: tính theo độ dài của mình, một sợi dài bị mắc nhiều hơn một sợi ngắn. Nhưng một sợi đủ dài thì bị điện trường kéo duỗi ra và luồn đầu vào lưới trước, như một con rắn. Từ đó trở đi, mỗi khúc dài thêm mang theo lực kéo của nó và lực cản của nó, như trong nước tự do. Mọi đoạn dài chạy gần như cùng một tốc độ. Trên bản gel đặt ra của chúng ta, mọi thứ từ 10 000 đến 48 500 cặp base nằm gọn trong 4 mm.

Gel thật cũng vậy. Các đường cong khớp với DNA từ 200 đến 48 500 cặp base thì trơn, và phẳng dần ở những đoạn dài [@vanwinkle2002]. Năm 1979 Edwin Southern thấy rằng vẽ độ dài theo *một chia cho quãng đường* cho một đường thẳng hơn so với dùng logarit [@southern1979]. Tập G2 dùng quy tắc này. Nó dời chỗ uốn đi, chứ không xoá được chỗ uốn.

Vậy người đọc có ba quy tắc. Chỉ đọc một vạch chưa biết khi nó nằm giữa hai vạch của thang. Khi nó đứng ở chỗ thang uốn cong, hãy đọc nó từ hai vạch láng giềng. Và hãy nêu khoảng thuộc về đúng chỗ đó: giữa 10 000 và 5 000, một milimét là 13 phần trăm.

::: pitfall pit:f7-07-longer-than-the-ladder (Cao hơn vạch trên cùng)
Một vạch nằm trên vạch cao nhất của thang thì không có độ dài từ bản gel này. Chỉ nói được là "hơn 10 000". Ở dưới vạch thấp nhất cũng thế.
:::

## Một vòng, ba vạch

Nấm men và vi khuẩn thường mang những vòng DNA nhỏ, dài vài nghìn cặp base, gọi là plasmid. Bản sao nào của vòng cũng có cùng số cặp base. Thế mà nó có thể cho ba vạch, như @fig:f7-07-three-shapes cho thấy.

Trong tế bào, vòng DNA tự xoắn lên mình nó, như dây của chiếc điện thoại bàn ngày trước. Dạng này thon và gọn, và nó lách nhanh qua lưới. Nếu một trong hai mạch bị đứt, sức căng xả hết, và vòng mở ra thành một vòng rộng. Nó vướng vào nhiều sợi lưới và ở lại phía sau. Nếu cả hai mạch đứt ở cùng một chỗ, vòng trở thành một đoạn thẳng. Đoạn đó đứng ở nơi thang chuẩn chỉ, vì thang chuẩn cũng gồm những đoạn thẳng.

::: figure fig:f7-07-three-shapes {fig=f7-07-three-shapes width=1 alt="Bên trái, một bản gel tối có bốn làn. Thang chuẩn có bảy vạch. Làn của các vòng nguyên có hai vạch, vạch trên yếu và vạch dưới mạnh. Làn tiếp theo có ba vạch: hai vạch ấy và một vạch ở giữa chúng. Làn mà mọi vòng đều bị cắt một lần chỉ có vạch giữa này. Các đường kẻ dẫn từ ba vạch tới ba hình vẽ: vòng mở ở trên, đoạn thẳng ở giữa, và vòng tự xoắn lên mình ở dưới."}
Một vòng 4 000 cặp base, một ví dụ với số đặt ra. Vòng xoắn đứng gần mức 2 300 của thang chuẩn, còn vòng mở gần mức 6 500. Đọc thành độ dài thì cả hai đều sai, vì thang chuẩn gồm những đoạn thẳng.
:::

Đây là câu trả lời cho tiên đoán thứ hai: nhiều nhất là ba vạch. Thứ tự trong hình là thứ tự thường gặp. Nó không phải là định luật, vì loại gel và điện trường có thể làm các khoảng cách thay đổi. Trong điện trường mạnh, một vòng mở lớn có khi còn không vào nổi gel, vì nó treo trên đầu tự do của một sợi lưới như chiếc nhẫn treo trên móc [@levenezimm1987].

Đối chứng nào phân biệt ba dạng với ba độ dài? Hãy cắt mọi vòng một lần ở cùng một chỗ, bằng một protein cắt tại một trình tự ngắn nhất định. Ba dạng của một vòng trở thành một vạch, ở đúng độ dài thật. Ba vòng có độ dài khác nhau vẫn là ba vạch.

::: check chk:f7-07-two-bands-ring
Một ống cho hai vạch, đọc được 2 300 và 6 500. Sau một lần cắt chỉ còn một vạch ở 4 000. Trong ống có bao nhiêu loại DNA, và vì sao tác giả cần đến làn đã cắt?
:::

## Cần hỏi gì ở một bản gel DNA

*Cái gì được đo?* Vị trí và ánh sáng của một thuốc nhuộm. *Phải giả định điều gì?* Rằng mẫu chưa biết là một đoạn thẳng, chạy trong cùng loại muối như thang chuẩn, và đứng ở nơi thang gần như là một đường thẳng. *Nó hỏng ra sao?* Vì chỗ uốn cong, vì các vòng, vì nụ cười, vì quá nhiều DNA trong một làn, hoặc vì hai đoạn cùng độ dài nằm trong một vạch. *Người đọc nên đòi xem gì?* Toàn bộ bản gel, một thang chuẩn có ghi số, một mẫu trắng, và một mẫu đã biết độ dài.
