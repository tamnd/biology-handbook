---
title: Lực kéo lên electron
source: content/F2-chemistry-for-biology/16-redox-and-metals/05-the-pull-on-electrons.md
source_hash: d57b676b
translator: agent:f2-ch16
reviewed_by: ""
---

Thả zinc vào copper sulphate và zinc tan ra trong khi copper kết lên. Thả copper vào zinc sulphate và không gì xảy ra. Phản ứng chạy một chiều chứ không chạy chiều kia. Có điều gì đó quyết định hướng: một số chất kéo electron mạnh hơn các chất khác, và các electron chảy về phía lực kéo mạnh hơn. Mục này đặt một con số cho lực kéo ấy.

::: definition def:f2-16-electrochemical-series (Dãy điện hoá) {lean="none: a term of chemistry, not a statement of mathematics"}
**Dãy điện hoá** là một danh sách các nửa phản ứng xếp theo thứ tự lực kéo của chúng lên electron, mỗi nửa kèm một điện áp đo được gọi là thế điện cực chuẩn của nó. Một thế cao, dương nghĩa là một lực kéo mạnh: nửa phản ứng ấy lấy electron sẵn sàng và chạy như một sự khử. Một thế thấp hoặc âm nghĩa là một lực kéo yếu: nửa phản ứng ấy nhường electron đi và chạy như một sự oxi hoá.
:::

Khi hai nửa phản ứng gặp nhau, nửa có thế cao hơn lấy các electron, và nửa có thế thấp hơn nhường chúng đi. Đó là quy tắc quyết định hướng. @fig:f2-16-electrochemical-series bày ra chiếc thang.

::: figure fig:f2-16-electrochemical-series {fig=f2-16-electrochemical-series width=0.82 alt="Một thang dọc các thế điện cực chuẩn tính bằng vôn, các chất oxi hoá mạnh ở trên cùng, các chất khử mạnh ở dưới cùng. Từ trên xuống: fluorine thành fluoride ở cộng 2,87 vôn, oxygen thành nước ở cộng 1,23, sắt ba thành sắt hai ở cộng 0,77, copper hai thành copper ở cộng 0,34, ion hydrogen thành hydrogen ở không, sắt hai thành sắt ở âm 0,44, zinc hai thành zinc ở âm 0,76, ion lithium thành lithium ở âm 3,04. Một mũi tên chỉ lên ở bên trái ghi nhãn kéo electron mạnh hơn, chất oxi hoá tốt hơn; một mũi tên chỉ xuống ở bên phải ghi nhãn nhường electron đi, chất khử tốt hơn."}
Dãy điện hoá, một chiếc thang của lực kéo. Gần trên cùng là các kẻ tham electron, các chất oxi hoá mạnh: fluorine và oxygen. Gần dưới cùng là các kẻ cho electron sẵn sàng, các chất khử mạnh: lithium và zinc. Zinc, thấp hơn copper, cho các electron của nó cho ion copper, nên zinc tan ra và copper kết lên. Copper, cao hơn zinc, sẽ không cho electron cho một ion zinc, nên chiều ngược không làm gì. Thế được đo so với nửa phản ứng hydrogen, đặt ở không theo thoả thuận.
:::

::: definition def:f2-16-cell-potential (Sức điện động) {lean="none: a term of chemistry, not a statement of mathematics"}
**Sức điện động** là điện áp mà một phản ứng oxi hoá - khử có thể tạo ra, bằng thế điện cực của nửa phản ứng lấy electron trừ đi thế điện cực của nửa phản ứng cho chúng. Khoảng cách giữa hai nửa phản ứng càng rộng, sức điện động càng lớn, và cú đẩy lên các electron qua dây càng mạnh.
:::

Với zinc và copper khoảng cách là $0.34 - (-0.76) = 1.10$ vôn, đó là vì sao một pin zinc và copper đơn cho khoảng một vôn.

Sức điện động nối thẳng trở lại [[gibbs-free-energy|năng lượng tự do Gibbs]] của Chương 11. Một phản ứng tự xảy ra khi thay đổi năng lượng tự do Gibbs của nó âm, và đó đúng là khi sức điện động dương. Mối nối là một phương trình ngắn:

$$ \Delta G = -n F E $$ {#eq:f2-16-nernst}

Ở đây $E$ là sức điện động, $n$ là số electron chuyển dời, và $F$ là hằng số Faraday, điện tích trên một mol electron. Dấu trừ mang toàn bộ ý nghĩa: một thế $E$ dương cho một $\Delta G$ âm, nên một phản ứng đẩy electron mạnh là một phản ứng tự xảy ra. Điện áp mà bạn có thể đo bằng một đồng hồ và sự tự diễn biến mà bạn gặp như một ý tưởng trừu tượng là cùng một thứ, nhìn theo hai cách. Đây là cây cầu giữa điện và năng lượng của các phản ứng, và sự sống dùng nó ở mọi quy mô.

::: principle prin:f2-16-electron-flow (Electron chảy về phía lực kéo mạnh hơn) {scope="any pair of redox half-reactions, from a metal in solution to the carriers of a living cell" evidence=ev:f2-16-volta}
Các electron chảy từ nửa phản ứng có thế điện cực thấp hơn tới nửa có thế cao hơn. Độ lớn của khoảng cách, sức điện động $E$, đo các electron bị đẩy mạnh đến đâu, và qua $\Delta G = -nFE$ nó đo phản ứng bị thúc đẩy để xảy ra mạnh đến đâu. Một tế bào sống, theo nghĩa này, là một cục pin ướt tí hon: nó giữ các kẻ cho electron và các kẻ nhận electron của nó tách ra và cho các electron rơi qua một chuỗi, thu lấy cú đẩy trên đường đi.
:::

Volta đã dựng cục pin đầu tiên chính từ khoảng cách này, từ lâu trước khi ai biết một electron là gì.

::: evidence ev:f2-16-volta (Hai kim loại khác nhau trong một lớp ẩm mặn cho một dòng điện ổn định)
*Câu hỏi.* Hai kim loại khác nhau, với một lớp ẩm mặn ở giữa, có thể cho một dòng điện ổn định không?

*Phương pháp.* Năm 1800 Alessandro Volta chồng các đĩa zinc và copper với tấm bìa ngâm nước muối giữa mỗi cặp, và nối hai đầu của chồng đĩa [@volta1800].

*Đối chứng.* Một chồng đĩa chỉ một kim loại, không có kim loại thứ hai, không cho dòng điện ổn định nào.

*Kết quả.* Chồng đĩa cho một dòng điện ổn định kéo dài, dòng đầu tiên trong lịch sử, và thêm nhiều cặp đĩa hơn cho một cú đẩy lớn hơn.

*Loại trừ.* Nó loại trừ ý rằng điện chỉ có thể đến như một tia lửa tích trữ đơn lẻ, như từ một thanh que được cọ xát.

*Còn bỏ ngỏ.* Chồng đĩa không chỉ ra cái gì mang dòng điện. Electron chỉ được tìm ra một thế kỉ sau.
:::

::: check chk:f2-16-series
Hãy dùng dãy điện hoá trong @fig:f2-16-electrochemical-series.

1. Các ion silver có thế điện cực $+0.80$ vôn. Nếu bạn nhúng một dải copper vào dung dịch silver nitrate, có gì xảy ra không? Hãy nói kim loại nào tan ra và kim loại nào kết lên.
2. Chất nào là chất oxi hoá mạnh hơn, fluorine hay oxygen mà bạn thở?
3. Hãy ước lượng sức điện động của một pin zinc và silver, dùng zinc ở $-0.76$ vôn và silver ở $+0.80$ vôn.
:::
