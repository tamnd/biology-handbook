---
title: Từng mắt xích một
source: content/M1-proteins-and-enzymes/03-reading-a-sequence/06-one-link-at-a-time.md
source_hash: "08d1a2f6"
translator: agent:m1-ch03
reviewed_by: ""
---

Một dải vé rất dễ đọc, dù nó dài đến đâu. Xé tấm vé đầu tiên, đọc nó, rồi xé tấm tiếp theo. Phần còn lại của dải vẫn nguyên, và mỗi lần lại có một đầu mới. Với nhãn vàng của Sanger, acid phải phá huỷ toàn bộ phần còn lại.

Pehr Edman, một nhà hoá học Thuỵ Điển, tìm ra một cái nhãn hoạt động như dải vé. Bài báo ra năm 1950 [@edman1950].

## Một cái nhãn mang theo một gốc

Thuốc thử là phenyl isothiocyanate, một vòng benzene mang nhóm N=C=S. Nó gắn vào nhóm amino tự do trong base nhẹ, như thuốc thử của Sanger. Điều mới là chuyện xảy ra tiếp theo. Trong acid *không có nước*, sulfur của cái nhãn quay lại và tấn công liên kết peptide đầu tiên của chuỗi. Liên kết này gãy và không liên kết nào khác gãy, vì không liên kết nào khác có sulfur ở bên cạnh. Và không có nước thì phần còn lại không bị thuỷ phân.

@fig:m1-03-edman-strip cho thấy một vòng.

::: mechanism mech:m1-03-edman (Phân cắt Edman, một vòng)
1. **Gắn.** Trong base nhẹ, nhóm amino tự do của gốc đầu tiên tấn công carbon của nhóm N=C=S. Cái nhãn giờ nằm trên gốc đầu tiên.
2. **Cắt.** Trong acid khan, sulfur của cái nhãn tấn công carbon carbonyl của gốc đầu tiên. Một vòng năm nguyên tử hình thành, và liên kết peptide đầu tiên gãy.
3. **Tách.** Cái vòng mang gốc đầu tiên được lấy ra bằng một dung môi. Chuỗi ở lại. Nó ngắn đi một gốc, và nó có một nhóm amino tự do mới.
4. **Gọi tên và lặp lại.** Cái vòng chuyển thành một dạng bền hơn, và tốc độ của nó trên một cột cho biết nó giữ gốc nào. Chuỗi đã ngắn đi trở lại bước 1.

::: figure fig:m1-03-edman-strip {fig=m1-03-edman-strip width=1 alt="Bốn phần. Phần 1: một vòng benzene với N nối đôi C nối đôi S ở phía trên đầu amino của một chuỗi, H2N, CH với R1, C nối đôi O, NH, chuỗi. Một mũi tên cong chạy từ nitrogen của chuỗi đến carbon nằm giữa N và S. Phần 2: cái nhãn đã nối với gốc đầu tiên, và một mũi tên cong chạy từ sulfur đến carbon của C nối đôi O. Phần 3: một vòng năm nguyên tử gồm S, C, N, CH với R1 và C nối đôi O mang NH và vòng benzene. Bên cạnh là chuỗi đã ngắn đi, H2N, CH với R2, C nối đôi O, NH, chuỗi. Phần 4: bốn hàng hạt, mỗi hàng ngắn hơn hàng trên một hạt, và hạt đã rời đi đứng ở bên với chữ của nó: F, V, N."}
:::
:::

Cả bốn bước ấy làm thành một vòng. Mỗi vòng cho một chữ cái.

::: definition def:m1-03-edman-degradation (Phân cắt Edman) {lean="none: the name of a chemical method"}
**Phân cắt Edman** là một phương pháp lấy từng gốc một khỏi đầu amino của một chuỗi và để phần còn lại nguyên vẹn. Nhờ thế có thể gọi tên các gốc lần lượt, gốc này sau gốc kia.
:::

Mỗi gốc rời đi cùng mạch bên R của riêng nó, nên có thể phân biệt các chữ: cái vòng của leucine chạy khác cái vòng của glycine. Năm 1967 Edman và Geoffrey Begg mô tả một cái máy tự làm mọi bước. Nó chạy hơn 15 vòng trong 24 giờ, và nó đọc 60 gốc đầu tiên của một myoglobin lấy từ cá voi [@edmanbegg1967].

## Vì sao nó dừng lại

Nếu mỗi vòng diễn ra hoàn hảo, bạn có thể đọc một chuỗi một nghìn gốc. Nó không hoàn hảo. Ở mỗi vòng có vài chuỗi lỡ một bước. Chúng tụt lại, và từ đó trở đi chúng cho chữ cái của vòng trước. Vì thế tín hiệu đúng yếu dần, và những chữ cái sai mạnh dần.

::: example ex:m1-03-edman-yield (Bạn đọc được bao xa?)
Cái máy năm 1967 đạt hiệu suất trên 98 phần trăm ở mỗi vòng. Hãy lấy 0,98. Sau vòng thứ nhất, 0,98 số chuỗi còn đúng nhịp, và sau vòng thứ hai là $0.98 \times 0.98$. Sau 60 vòng, đó là
$$ 0.98^{60} = 0.30. $$
Cứ mười chuỗi thì ba chuỗi còn đúng nhịp. Các chuỗi kia chậm một, hai hay nhiều chữ cái hơn.

Bây giờ hãy đổi hiệu suất đi một phần trăm. Với 0,97 còn $0.97^{60} = 0.16$ đúng nhịp, và với 0,99 còn $0.99^{60} = 0.55$. @fig:m1-03-edman-yield vẽ cả ba. Nếu bạn đọc được chừng nào còn 30 phần trăm đúng nhịp, thì 0,97 đưa bạn đến gốc 39, 0,98 đến gốc 59 và 0,99 đến gốc 119.
:::

::: figure fig:m1-03-edman-yield {fig=m1-03-edman-yield width=1 alt="Một đồ thị với số vòng từ 0 đến 120 trên trục ngang và phần chuỗi còn đúng nhịp từ 0 đến 1 trên trục đứng. Ba đường cong đi xuống từ 1. Đường của hiệu suất 0,97 thấp nhất, đường của 0,98 ở giữa và đường của 0,99 cao nhất. Một đường ngang đứt nét ở 0,3. Ba đường cong cắt nó ở khoảng 40, 60 và 120 vòng."}
Phần chuỗi còn đúng nhịp, tính từ ba hiệu suất của một vòng. Đường đứt nét ở 0,3 là giới hạn gần đúng để đọc.
:::

Vậy với một protein dài, kế hoạch cũ trở lại. Hãy cắt chuỗi bằng trypsin, đọc mỗi mảnh bằng máy, cắt mẫu thứ hai bằng một enzyme khác, rồi xếp các mảnh theo những chỗ gối nhau. Bằng cách này C. H. W. Hirs, Stanford Moore và William Stein tìm ra trình tự của ribonuclease, enzyme đầu tiên có trình tự được biết [@hirs1960].

Thuốc thử cũng cần một nhóm amino tự do ở gốc đầu tiên. Nhiều protein trong chính tế bào chúng ta mang một nhóm acetyl ở đó. Khi ấy vòng đầu tiên thậm chí không bắt đầu, và cái máy không đọc được gì.

::: check chk:m1-03-edman-first-three
Cái máy nhận chuỗi B của insulin. Ba chữ cái nào ra đầu tiên? Và chữ cái nào ra nếu bạn cho nó cả insulin, với hai chuỗi, sau khi các cầu đã bị bẻ gãy?
:::

::: check chk:m1-03-late-chains
Ở vòng 20 của một lượt chạy, máy cho tín hiệu mạnh của glycine và tín hiệu yếu của arginine. Ở vòng 19 arginine mạnh. Tín hiệu yếu ấy là gì, và ở vòng 40 nó sẽ yếu hơn hay mạnh hơn?
:::
